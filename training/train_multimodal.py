# training/train_multimodal.py

import os
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import transforms
import torch.nn.functional as F
import pandas as pd
from model.multimodal_model import MultimodalNet  # ensure this exists
from model.multimodal_dataset import MultimodalBrainDataset
import warnings
warnings.filterwarnings("ignore")

# ----- Config -----
BATCH_SIZE = 16
EPOCHS = 10
LR = 1e-4
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ----- Paths -----
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # training folder
PROJECT_DIR = os.path.abspath(os.path.join(BASE_DIR, ".."))
IMG_DIR_TRAIN = os.path.join(PROJECT_DIR, "datasets", "preprocessed", "train")
IMG_DIR_TEST = os.path.join(PROJECT_DIR, "datasets", "preprocessed", "test")
TRAIN_CSV = os.path.join(PROJECT_DIR, "datasets", "preprocessed", "metadata_train.csv")
TEST_CSV = os.path.join(PROJECT_DIR, "datasets", "preprocessed", "metadata_test.csv")

# Check files exist
print(f"[INFO] TRAIN_CSV exists? {os.path.exists(TRAIN_CSV)}")
print(f"[INFO] TEST_CSV exists? {os.path.exists(TEST_CSV)}")
print(f"[INFO] IMG_DIR_TRAIN exists? {os.path.exists(IMG_DIR_TRAIN)}")
print(f"[INFO] IMG_DIR_TEST exists? {os.path.exists(IMG_DIR_TEST)}")

# ----- Transforms -----
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

# ----- Load datasets -----
print("[INFO] Loading datasets...")
train_dataset = MultimodalBrainDataset(TRAIN_CSV, img_dir=IMG_DIR_TRAIN, transform=transform)
test_dataset = MultimodalBrainDataset(TEST_CSV, img_dir=IMG_DIR_TEST, transform=transform)

train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)
test_loader = DataLoader(test_dataset, batch_size=BATCH_SIZE, shuffle=False)

# ----- Model -----
num_classes = len(train_dataset.df['label'].unique())
print(f"[INFO] Number of classes: {num_classes}")
model = MultimodalNet(num_classes=num_classes).to(DEVICE)

# ----- Loss & optimizer -----
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=LR)

# ----- Training loop -----
print("[INFO] Starting training...")
for epoch in range(EPOCHS):
    model.train()
    running_loss = 0.0
    correct = 0
    total = 0

    for i, (imgs, tabular, labels) in enumerate(train_loader):
        imgs, tabular, labels = imgs.to(DEVICE), tabular.to(DEVICE), labels.to(DEVICE)

        optimizer.zero_grad()
        outputs = model(imgs, tabular)

        # Avoid NaN issue
        if torch.isnan(outputs).any():
            print(f"[WARNING] NaN detected in outputs, skipping batch {i}")
            continue

        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        running_loss += loss.item() * imgs.size(0)
        _, predicted = torch.max(outputs, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()

        if i % 10 == 0:
            print(f"[INFO] Epoch {epoch+1}, Batch {i}, Loss: {loss.item():.4f}")

    epoch_loss = running_loss / total
    epoch_acc = correct / total

    # Confidence per batch
    softmax_conf = F.softmax(outputs, dim=1)
    batch_conf = softmax_conf.max(dim=1)[0].mean().item()

    print(f"[INFO] Epoch [{epoch+1}/{EPOCHS}] - Loss: {epoch_loss:.4f}, Accuracy: {epoch_acc:.4f}, Confidence: {batch_conf:.4f}")

# ----- Save model -----
os.makedirs(os.path.join(PROJECT_DIR, "models", "saved"), exist_ok=True)
save_path = os.path.join(PROJECT_DIR, "models", "saved", "multimodal_model.pth")
torch.save(model.state_dict(), save_path)
print(f"[INFO] Model saved at {save_path}")