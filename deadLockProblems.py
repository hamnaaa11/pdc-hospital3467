# Deadlock - two doctors wait for each other (simulation)
# Run directly: python deadLockProblems.py

print("Dr. Sara is waiting for a report from Dr. Ali.")
print("Dr. Ali is waiting for a report from Dr. Sara.")
print("Neither sends first, so neither can continue. This is a deadlock.")
print()
print("Safe approach:")
print("Dr. Sara sends first and then receives.")
print("Dr. Ali receives first and then sends.")
