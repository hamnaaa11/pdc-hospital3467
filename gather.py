# Gather - collect patient counts from all wards
# Run directly: python gather.py

ward_patients = {"ICU": 4, "Children": 12, "Surgical": 9, "Emergency": 7}
collected = []

for ward, count in ward_patients.items():
    print(f"{ward} ward reported {count} patients")
    collected.append(count)

print("Gathered at reception:", collected)
