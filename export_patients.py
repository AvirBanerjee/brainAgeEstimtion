from models import Patient
from extensions import db
from app import app  # ya jahan tera Flask app initialize hua hai
import os

def export_patients_by_disease(disease_name, output_file="patients_export.txt"):
    with app.app_context():
        # Fetch patients with given disease (case-insensitive)
        patients = Patient.query.filter(Patient.predicted_disease.ilike(f"%{disease_name}%")).all()
        
        if not patients:
            print(f"No patients found with disease: {disease_name}")
            return
        
        # Ensure output folder exists
        os.makedirs(os.path.dirname(output_file) or ".", exist_ok=True)

        with open(output_file, "w", encoding="utf-8") as f:
            for patient in patients:
                f.write(f"Full Name: {patient.full_name}\n")
                f.write(f"Gender: {patient.gender}\n")
                f.write(f"Date of Birth: {patient.dob}\n")
                f.write(f"Age: {patient.age} years\n")
                f.write(f"Blood Group: {patient.blood_group}\n")
                f.write(f"Phone: {patient.phone}\n")
                f.write(f"Email: {patient.email}\n")
                f.write(f"Address: {patient.address}\n")
                f.write(f"BP Systolic: {patient.bp_systolic}\n")
                f.write(f"BP Diastolic: {patient.bp_diastolic}\n")
                f.write(f"Marital Status: {patient.marital_status}\n")
                f.write(f"National ID: {patient.national_id}\n")
                f.write(f"Emergency Contact: {patient.emergency_contact}\n")
                f.write(f"Medical History: {patient.medical_history}\n")
                f.write(f"Current Medications: {patient.current_medications}\n")
                f.write(f"Allergies: {patient.allergies}\n")
                f.write(f"Ongoing Treatments: {patient.ongoing_treatments}\n")
                f.write(f"Family History: {patient.family_history}\n")
                f.write(f"Immunization History: {patient.immunization_history}\n")
                f.write(f"Lifestyle Info: {patient.lifestyle_info}\n")
                f.write(f"MRI File: {patient.mri_file}\n")
                f.write(f"Predicted Age: {patient.predicted_age} years\n")
                f.write(f"Age Confidence: {patient.age_confidence}%\n")
                f.write(f"Predicted Disease: {patient.predicted_disease}\n")
                f.write(f"Disease Confidence: {patient.disease_confidence}%\n")
                f.write("-" * 50 + "\n")
        
        print(f"Exported {len(patients)} patients with disease '{disease_name}' to {output_file}")
        

if __name__ == "__main__":
    disease_input = input("Enter disease name to export patients: ")
    export_patients_by_disease(disease_input)
