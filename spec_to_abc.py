import pandas as pd
import numpy as np
import tensorflow as tf
import tensorflow.data.Dataset as Dataset


class SpectrogramToABCDataset(Dataset):
    def __init__(self, manifest_csv, split="train"):
        df = pd.read_csv(manifest_csv)
        self.df = df[df["split"] == split].reset_index(drop=True)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]
        spec = np.load(row["spectrogram_path"])
        with open(row["abc_path"], encoding="utf-8") as f:
            abc = f.read()
        return spec, abc, row["id"]
