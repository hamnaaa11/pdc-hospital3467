# Reduction - add up the bills of all departments
# Run directly: python reduction.py

bills = {"Consultation": 2000, "Lab": 3500, "Pharmacy": 1200, "Ward": 5000}

for department, amount in bills.items():
    print(f"{department}: Rs {amount}")

print("Total bill: Rs", sum(bills.values()))
