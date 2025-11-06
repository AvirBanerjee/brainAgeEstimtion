import torch
import torch.nn.functional as F
from torchvision import transforms
from PIL import Image
import os
from model.multimodal_model import MultimodalModel

# Paths
MODEL_PATH = "saved_models/multimodal.pth"
CLASS_LABELS = ["Alzheimer", "Tumor", "Stroke", "Normal"]

# ================================
# Load Model
# ================================
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

model = MultimodalModel(num_classes=len(CLASS_LABELS), tabular_in=4).to(device)

if os.path.exists(MODEL_PATH):
    state_dict = torch.load(MODEL_PATH, map_location=device)
    model.load_state_dict(state_dict)
    print("[INFO] Multimodal model loaded successfully ✅")
else:
    print("[WARNING] Model not found, using untrained weights ⚠️")

model.eval()

# ================================
# Image Preprocessing
# ================================
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

# ================================
# Prediction Function
# ================================
def predict(image_path, tabular_data=None):
    """
    Predict class from MRI + optional tabular data
    Args:
        image_path (str): Path to MRI image
        tabular_data (list/tuple): [age, bp_systolic, bp_diastolic, other_feature]
    Returns:
        (pred_class, confidence)
    """
    # Load image
    img = Image.open(image_path).convert("RGB")
    img = transform(img).unsqueeze(0).to(device)

    # Handle tabular input
    if tabular_data is not None:
        tab = torch.tensor([tabular_data], dtype=torch.float32).to(device)
    else:
        tab = torch.zeros((1, 4)).to(device)

    # Model inference
    with torch.no_grad():
        out = model(img, tab)
        probs = F.softmax(out, dim=1)
        conf, pred = torch.max(probs, 1)

    return CLASS_LABELS[pred.item()], round(conf.item() * 100, 2)
