# All-to-All - every department sends a message to every department
# Run directly: python alltoall.py

departments = ["Reception", "Lab", "Pharmacy", "Ward"]

for sender in departments:
    for receiver in departments:
        print(f"{sender} -> {receiver}: daily update")
