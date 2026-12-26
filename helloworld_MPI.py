# Hello World - each doctor greets (simulated processes)
# Run directly: python helloworld_MPI.py

number_of_doctors = 4

for doctor_id in range(number_of_doctors):
    print(f"Hello from doctor {doctor_id} of {number_of_doctors}")
