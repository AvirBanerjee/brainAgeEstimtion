from utils.predictor import predict_age_and_disease

# 🔹 Apne test MRI image ka path yahan likh
img_path = r"uploads/0af6a884bd0c4264b32a890f2f43e280_OAS1_0003_MR1_mpr-1_113.jpg"

pred_age, disease, confidence = predict_age_and_disease(img_path)

print("\n=============================")
print(f"🧓 Predicted Age: {pred_age} years")
print(f"🧠 Predicted Disease: {disease}")
print(f"📊 Confidence: {confidence}%")
print("=============================\n")

