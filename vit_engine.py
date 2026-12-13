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


def predict_from_heatmaps(uploaded_files_dict, season_name, model, meta):
  """uploaded_files_dict: {'CO': file_bytes, 'NO2': file_bytes, ...}"""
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

  x_tensor = torch.tensor(
      np.stack(channels, axis=0), dtype=torch.float32
  ).unsqueeze(0)
  season_map = {
      "Summer": 0.0,
      "Monsoon": 0.25,
      "Post-Monsoon": 0.70,
      "Winter": 1.0,
  }
  season_val = season_map.get(season_name, 0.5)

  s_tensor = torch.tensor([[season_val]], dtype=torch.float32)

  with torch.no_grad():
    pred_aqi_norm, pred_maps_tensor = model(x_tensor, s_tensor)

  pred_aqi = round(float(pred_aqi_norm.item()) * meta["aqi_scale"], 1)
  pred_maps = pred_maps_tensor.squeeze(0).numpy()  # Shape: (6, 128, 128)

  # Render 6 individual pollutant heatmaps with color index bar
  indiv_figs = {}
  for idx, pol in enumerate(pollutants):
    fig, ax = plt.subplots(figsize=(3.5, 3.0))
    im = ax.imshow(pred_maps[idx], cmap="turbo", vmin=0.0, vmax=1.0)
    ax.set_title(f"Future {pol} Heatmap", fontsize=10, fontweight="bold")
    ax.axis("off")
    cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Normalized Index", fontsize=8)
    plt.tight_layout()
    indiv_figs[pol] = fig

  # Render 1 combined composite AQI spatial heatmap
  combined_grid = np.mean(pred_maps, axis=0)
  comp_fig, ax = plt.subplots(figsize=(5.5, 4.5))
  im = ax.imshow(combined_grid, cmap="jet", vmin=0.0, vmax=1.0)
  ax.set_title(
      f"Combined Multi-Pollutant Future AQI Map (Est. AQI: {pred_aqi})",
      fontsize=11,
      fontweight="bold",
  )
  ax.axis("off")
  cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
  cbar.set_label("Composite Pollution Index (0 = Low, 1 = Severe)", fontsize=9)
  plt.tight_layout()

  return pred_aqi, indiv_figs, comp_fig
