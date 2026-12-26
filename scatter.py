# Scatter - give one patient to each doctor
# Run directly: python scatter.py

patients = [101, 102, 103, 104]

for doctor_id, patient in enumerate(patients):
    print(f"Doctor {doctor_id} received patient {patient}")
