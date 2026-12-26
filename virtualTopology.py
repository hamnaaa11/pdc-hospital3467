# Virtual Topology - wards arranged in a ring
# Run directly: python virtualTopology.py

wards = ["ICU", "Children", "Surgical", "Emergency"]

for i, ward in enumerate(wards):
    left = wards[(i - 1) % len(wards)]
    right = wards[(i + 1) % len(wards)]
    print(f"{ward}: left neighbour = {left}, right neighbour = {right}")
