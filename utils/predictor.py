# import tensorflow as tf
# import numpy as np
# from tensorflow.keras.models import load_model
# from tensorflow.keras.preprocessing import image

# MODEL_PATH = "model/saved/multitask_brain_model.h5"
# IMG_SIZE = (128, 128)

# # Load model
# model = load_model(MODEL_PATH)

# CLASS_NAMES = ["No Dementia", "Very Mild Dementia", "Mild Dementia", "Alzheimer"]  # adjust as per training
# MAX_AGE = 100  # Dataset ka max age (adjust if different)

# def predict_age_and_disease(img_path):
#     # Preprocess image
#     img = image.load_img(img_path, target_size=IMG_SIZE)
#     img_array = image.img_to_array(img) / 255.0
#     img_array = np.expand_dims(img_array, axis=0)

#     # Predict
#     preds = model.predict(img_array)

#     # Handle multi-output safely
#     predicted_age = 0.0
#     disease_probs = np.zeros(len(CLASS_NAMES))

#     if isinstance(preds, list) and len(preds) == 2:
#         # --- Regression Output (Age) ---
#         age_array = np.array(preds[0])
#         if age_array.ndim == 2:
#             predicted_age = float(age_array[0][0])
#         elif age_array.ndim == 1:
#             predicted_age = float(age_array[0])
#         else:
#             predicted_age = 0.0

#         # ----- FIX: Convert normalized age back to original scale -----
#         predicted_age = predicted_age * MAX_AGE
#         # --------------------------------------------------------------

#         # --- Classification Output (Disease) ---
#         disease_array = np.array(preds[1])
#         if disease_array.ndim == 2:
#             disease_probs = disease_array[0]
#         elif disease_array.ndim == 1:
#             disease_probs = disease_array
#         else:
#             disease_probs = np.zeros(len(CLASS_NAMES))
#     else:
#         # Fallback for single-output model
#         predicted_age = 0.0
#         disease_probs = np.zeros(len(CLASS_NAMES))

#     # --- Disease Prediction ---
#     predicted_class_idx = int(np.argmax(disease_probs))
#     predicted_disease = CLASS_NAMES[predicted_class_idx]
#     confidence = float(np.max(disease_probs))

#     return round(predicted_age, 2), predicted_disease, confidence

import tensorflow as tf
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# --- Model Path and Config ---
MODEL_PATH = "model/saved/multitask_brain_model.h5"
IMG_SIZE = (128, 128)

# --- Clear old sessions & load model ---
tf.keras.backend.clear_session()
model = load_model(MODEL_PATH, compile=False)

# --- Labels ---
CLASS_NAMES = ["No Dementia", "Very Mild Dementia", "Mild Dementia", "Alzheimer"]

# --- Normalization reference (adjust per training) ---
AGE_MEAN = 36.0  # average brain age in dataset
AGE_STD = 12.0   # std deviation (variation)
MAX_AGE = 100.0  # upper bound for normalized scaling


def predict_age_and_disease(img_path):
    """Predicts brain age and disease type from MRI image."""
    # --- Preprocess Image ---
    img = image.load_img(img_path, target_size=IMG_SIZE)
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # --- Model Prediction ---
    preds = model.predict(img_array, verbose=0)

    predicted_age = 0.0
    disease_probs = np.zeros(len(CLASS_NAMES))

    if isinstance(preds, list) and len(preds) == 2:
        age_array = np.array(preds[0])
        disease_array = np.array(preds[1])

        # ---- 🧓 Handle Age Normalization ----
        if age_array.size > 0:
            raw_age = float(age_array.flatten()[0])

            # if normalized 0–1
            if 0 <= raw_age <= 1:
                predicted_age = raw_age * MAX_AGE
            # if standardized (-1 to 1)
            elif -1 <= raw_age <= 1:
                predicted_age = (raw_age * AGE_STD) + AGE_MEAN
            else:
                predicted_age = raw_age  # raw value if already in years
        else:
            predicted_age = 0.0

        # ---- 🧠 Handle Disease Probabilities ----
        if disease_array.ndim == 2:
            disease_probs = disease_array[0]
        else:
            disease_probs = disease_array

    # --- Final Disease Output ---
    predicted_class_idx = int(np.argmax(disease_probs))
    predicted_disease = CLASS_NAMES[predicted_class_idx]
    confidence = float(np.max(disease_probs)) * 100

    # --- Debugging Logs ---
    print("\n🔍 Raw model output:")
    print("Age head:", preds[0])
    print("Disease head:", preds[1])
    print(f"👉 Scaled Age: {predicted_age:.2f} years")
    print(f"🧠 Disease Probabilities: {disease_probs}")
    print(f"✅ Predicted: {predicted_disease} ({confidence:.2f}%)")

    # --- Return Results ---
    return round(predicted_age, 2), predicted_disease, round(confidence, 2)
