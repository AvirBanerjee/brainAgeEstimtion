import torch
import torch.nn as nn
import torchvision.models as models

class MultimodalModel(nn.Module):
    def __init__(self, num_classes=6, tabular_in=2):  # checkpoint ke hisaab se
        super(MultimodalModel, self).__init__()

        # CNN for images
        base_model = models.resnet18(weights=None)
        num_ftrs = base_model.fc.in_features  # 512
        base_model.fc = nn.Identity()
        self.cnn = base_model

        # FC for tabular data (checkpoint: [32, 2] -> hidden 32)
        self.tabular_fc = nn.Sequential(
            nn.Linear(tabular_in, 32),
            nn.ReLU(),
            nn.Linear(32, 32),
            nn.ReLU()
        )

        # Combined classifier
        self.classifier = nn.Sequential(
            nn.Linear(num_ftrs + 32, 128),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(128, num_classes)  # 6 classes in checkpoint
        )

    def forward(self, img, tabular):
        img_feat = self.cnn(img)
        tab_feat = self.tabular_fc(tabular)
        combined = torch.cat((img_feat, tab_feat), dim=1)
        out = self.classifier(combined)
        return out
