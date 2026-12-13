import io
import json
import cv2
import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn as nn


class VayuSpatioTemporalViT(nn.Module):

  def __init__(self, in_channels=6, img_size=128, embed_dim=128, patch_size=16):
    super().__init__()
    self.num_patches = (img_size // patch_size) ** 2
    self.patch_embed = nn.Conv2d(
        in_channels, embed_dim, kernel_size=patch_size, stride=patch_size
    )
    self.pos_embed = nn.Parameter(
        torch.randn(1, self.num_patches + 1, embed_dim) * 0.02
    )
    self.season_proj = nn.Linear(1, embed_dim)
    encoder_layer = nn.TransformerEncoderLayer(
        d_model=embed_dim,
        nhead=4,
        dim_feedforward=256,
        dropout=0.1,
        batch_first=True,
    )
    self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=3)
    self.aqi_head = nn.Sequential(
        nn.Linear(embed_dim, 64), nn.ReLU(), nn.Linear(64, 1), nn.Sigmoid()
    )
    self.map_decoder = nn.Sequential(
        nn.ConvTranspose2d(embed_dim, 64, kernel_size=4, stride=4),
        nn.ReLU(),
        nn.ConvTranspose2d(64, 32, kernel_size=4, stride=4),
        nn.ReLU(),
        nn.Conv2d(32, in_channels, kernel_size=3, padding=1),
        nn.Sigmoid(),
    )

  def forward(self, x, season):
    B = x.shape[0]
    patches = self.patch_embed(x).flatten(2).transpose(1, 2)
    season_token = self.season_proj(season).unsqueeze(1)
    tokens = torch.cat([season_token, patches], dim=1) + self.pos_embed
    encoded = self.transformer(tokens)
    pred_aqi = self.aqi_head(encoded[:, 0, :])
    spatial_tokens = encoded[:, 1:, :].transpose(1, 2).view(B, -1, 8, 8)
    pred_maps = self.map_decoder(spatial_tokens)
    return pred_aqi, pred_maps


def load_vit_model(
    model_path="vayupragya_vit_model.pth", meta_path="vit_metadata.json"
):
  with open(meta_path, "r") as f:
    meta = json.load(f)
  model = VayuSpatioTemporalViT(
      in_channels=len(meta["pollutants"]), img_size=meta["img_size"]
  )
  model.load_state_dict(
      torch.load(model_path, map_location=torch.device("cpu"))
  )
  model.eval()
  return model, meta


from datetime import timedelta

def get_season_from_date(target_date):
    month = target_date.month
    if month in {12, 1, 2}:
        return "Winter", 1.0
    elif month in {3, 4, 5}:
        return "Summer", 0.0
    elif month in {6, 7, 8, 9}:
        return "Monsoon", 0.25
    else:
        return "Post-Monsoon", 0.70

def get_cpcb_category(aqi):
    if aqi <= 50: return "Good"
    elif aqi <= 100: return "Satisfactory"
    elif aqi <= 200: return "Moderate"
    elif aqi <= 300: return "Poor"
    elif aqi <= 400: return "Very Poor"
    else: return "Severe"

def render_date_heatmaps(pred_maps, date_str, season_name, pred_aqi, pollutants):
    """Renders 6 individual pollutant heatmaps + 1 combined composite heatmap for a single date."""
    indiv_figs = {}
    for idx, pol in enumerate(pollutants):
        fig, ax = plt.subplots(figsize=(3.4, 2.9))
        im = ax.imshow(pred_maps[idx], cmap="turbo", vmin=0.0, vmax=1.0)
        ax.set_title(f"{pol} ({date_str})", fontsize=9.5, fontweight="bold")
        ax.axis("off")
        cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        cbar.set_label("Index", fontsize=8)
        plt.tight_layout()
        indiv_figs[pol] = fig

    combined_grid = np.mean(pred_maps, axis=0)
    comp_fig, ax = plt.subplots(figsize=(5.5, 4.3))
    im = ax.imshow(combined_grid, cmap="jet", vmin=0.0, vmax=1.0)
    ax.set_title(
        f"Combined Future AQI Map — {date_str} ({season_name}) | Est. AQI: {pred_aqi}",
        fontsize=10,
        fontweight="bold",
    )
    ax.axis("off")
    cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Composite Pollution Index (0 = Low, 1 = Severe)", fontsize=9)
    plt.tight_layout()

    return indiv_figs, comp_fig

def predict_date_range_from_heatmaps(uploaded_files_dict, base_date, from_date, to_date, model, meta):
    """Steps day-by-day from `base_date` (Today) and generates numeric AQI + heatmaps for every date in `from_date`..`to_date`."""
    t_r, b_r, l_r, r_r = meta["crop_ratios"]
    img_size = meta["img_size"]
    pollutants = meta["pollutants"]

    channels = []
    for pol in pollutants:
        file_bytes = np.asarray(bytearray(uploaded_files_dict[pol]), dtype=np.uint8)
        gray = cv2.imdecode(file_bytes, cv2.IMREAD_GRAYSCALE)
        h, w = gray.shape
        cropped = gray[int(h * t_r) : int(h * b_r), int(w * l_r) : int(w * r_r)]
        channels.append(cv2.resize(cropped, (img_size, img_size)) / 255.0)

    x_tensor = torch.tensor(np.stack(channels, axis=0), dtype=torch.float32).unsqueeze(0)
    total_days = (to_date - base_date).days

    daily_results = []
    with torch.no_grad():
        for step in range(1, total_days + 1):
            curr_date = base_date + timedelta(days=step)
            season_name, season_val = get_season_from_date(curr_date)
            s_tensor = torch.tensor([[season_val]], dtype=torch.float32)

            pred_aqi_norm, pred_maps_tensor = model(x_tensor, s_tensor)
            x_tensor = pred_maps_tensor  # Autoregressive step to next day

            if curr_date >= from_date:
                pred_aqi = round(float(pred_aqi_norm.item()) * meta["aqi_scale"], 1)
                pred_maps = pred_maps_tensor.squeeze(0).numpy()
                date_str = curr_date.strftime("%d %b %Y")
                indiv_figs, comp_fig = render_date_heatmaps(
                    pred_maps, date_str, season_name, pred_aqi, pollutants
                )
                daily_results.append({
                    "Date": curr_date.strftime("%Y-%m-%d"),
                    "Date_Label": date_str,
                    "Season": season_name,
                    "DL_AQI": pred_aqi,
                    "Category": get_cpcb_category(pred_aqi),
                    "indiv_figs": indiv_figs,
                    "comp_fig": comp_fig,
                })

    return daily_results

