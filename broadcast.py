# Broadcast - one announcement reaches all wards
# Run directly: python broadcast.py

wards = ["ICU", "Children", "Surgical", "Emergency"]
message = "Doctor's round starts at 9 AM"

for ward in wards:
    print(f"{ward} ward received: {message}")
