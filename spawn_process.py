import multiprocessing
import time


def treat_patient(patient_id):
    print(f"Patient {patient_id} is being treated", flush=True)
    time.sleep(2)
    print(f"Patient {patient_id} treatment completed", flush=True)


if __name__ == "__main__":
    processes = [multiprocessing.Process(target=treat_patient, args=(i,)) for i in (101, 102, 103)]
    for p in processes:
        p.start()
    for p in processes:
        p.join()
    print("All patients have been treated!")
