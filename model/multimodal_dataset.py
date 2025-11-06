import os
import pandas as pd
import torch
from torch.utils.data import Dataset
from PIL import Image

class MultimodalBrainDataset(Dataset):
    def __init__(self, csv_file, img_dir, transform=None):
        """
        Multimodal Dataset for Brain MRI disease classification.
        - csv_file: CSV with 'filepath' and 'label' columns
        - img_dir: folder where images are stored
        - transform: torchvision transforms for images
        """
        self.df = pd.read_csv(csv_file)
        self.img_dir = img_dir
        self.transform = transform

        # Map string labels to numeric IDs if needed
        if self.df['label'].dtype == "object":
            self.label_map = {name: idx for idx, name in enumerate(self.df['label'].unique())}
            self.df['label'] = self.df['label'].map(self.label_map)
        else:
            self.label_map = None

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]

        # Load image
        img_path = os.path.join(self.img_dir, row['filepath'])
        image = Image.open(img_path).convert("RGB")
        if self.transform:
            image = self.transform(image)

        # Tabular dummy (placeholder, for multimodal model input)
        tabular = torch.zeros(4, dtype=torch.float32)

        # Label
        label = torch.tensor(row['label'], dtype=torch.long)

        return image, tabular, label
