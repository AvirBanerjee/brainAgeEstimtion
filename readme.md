# 🧠 Brain Age Estimation & Disease Prediction using MRI Scans

This project predicts **brain age** and detects **neurological diseases** (Alzheimer, Tumor, Stroke, etc.) from **MRI images** using **Deep Learning (CNN)**.  
It also provides a **Flask-based UI** for doctors to upload MRI scans and get predictions with **confidence scores**.

---

## 📊 Datasets Used

1. **OASIS (Cross-Sectional & Longitudinal)**  
   - For Age Prediction & Dementia-related analysis  
   - [OASIS Cross-Sectional](https://www.oasis-brains.org/#data)  
   - [OASIS Longitudinal](https://www.oasis-brains.org/#data)

2. **Alzheimer Dataset**  
   - Train/Test split provided  
   - [Kaggle Alzheimer Dataset](https://www.kaggle.com/datasets/sachinkumar413/alzheimer-mri-dataset)

3. **Brain Tumor Dataset**  
   - MRI images labeled as `Yes` (Tumor) / `No` (No Tumor)  
   - [Brain Tumor Dataset (Kaggle)](https://www.kaggle.com/datasets/navoneel/brain-mri-images-for-brain-tumor-detection)

4. **Brain Stroke MRI Dataset**  
   - Different types of strokes (Ischemic, Hemorrhagic, etc.)  
   - [Brain Stroke MRI Dataset (Kaggle)](https://www.kaggle.com/datasets/ahmedhamada0/brain-stroke-mri-images-dataset)

5. **SimonGraves Dataset**  
   - For multiple brain MRI conditions  
   - [SimonGraves Dataset](https://www.kaggle.com/datasets/simonesestito/brain-mri-dataset)

---

## 📂 Project Structure

rain_age_project/
│── app.py # Flask app entry point
│── extensions.py # DB initialization (SQLAlchemy)
│── models.py # Database models (User, Patient)
│── utils/
│ └── predictor.py # Age + Disease + Confidence prediction
│── dataset_preprocessing/
│ ├── preprocess_images.py # Preprocessing & CSV creation
│ └── create_metadata.py # Metadata creation from datasets
│── templates/
│ ├── base.html # Common layout
│ ├── login.html # Login page
│ ├── signup.html # Signup page
│ ├── dashboard.html # Dashboard showing patients
│ ├── predict.html # Form to upload MRI & patient details
│ └── result.html # Prediction results with confidence
│── static/
│ └── uploads/ # Uploaded MRI images
│── datasets/
│ ├── oasis/ # OASIS CSVs
│ │ ├── oasis_cross-sectional.csv
│ │ └── oasis_longitudinal.csv
│ ├── alzheimer/ # Alzheimer MRI dataset
│ ├── tumor/ # Tumor dataset (yes/no folders)
│ ├── stroke/ # Stroke dataset
│ └── simongraves/ # SimonGraves dataset
│── requirements.txt # Dependencies
└── README.md # Project Documentation

---

## ⚙️ Installation & Setup

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/brain-age-disease-prediction.git
   cd brain-age-disease-prediction

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt

python dataset_preprocessing/preprocess_images.py

python train_model.py

python app.py

# 🧠 Model Flow

Input → MRI Image uploaded

Preprocessing → Resize, normalize, augment

Model → CNN / Transfer Learning (MobileNet, ResNet, etc.)

Outputs:

Predicted Age (regression)

Predicted Disease (classification: Alzheimer / Tumor / Stroke / Normal)

Confidence Score (% probability)

## 🎨 UI Flow

Login / Signup → Secure doctor access

Dashboard → List of all patients with predictions

Predict Page → Upload MRI + patient details

Result Page → Shows MRI + Predicted Age + Disease + Confidence Score

History → Previous patients stored in database

## 📌 File Explanations

app.py → Flask entry point

app_routes.py → Handles routes (dashboard, predict, result, login, signup)

predictor.py → Loads trained model & predicts Age + Disease + Confidence

models.py → Database models (User, Patient with medical info + predictions)

dashboard.html → Table of patients with MRI previews

result.html → Displays predictions & confidence in clean UI

🚀 Future Improvements

Add more disease types (Parkinson’s, Epilepsy)

Deploy on cloud (Heroku / AWS / Render)

Use Vision Transformers for higher accuracy

Add Doctor’s Notes & PDF report export

## Contributors

Ashutosh Banerjee – Project Owner
