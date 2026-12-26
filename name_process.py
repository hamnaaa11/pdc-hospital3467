import multiprocessing
import time


def check_patient(patient_id):
    name = multiprocessing.current_process().name
    print(f"{name}: checking patient {patient_id}", flush=True)
    time.sleep(2)
    print(f"{name}: patient {patient_id} done", flush=True)


if __name__ == "__main__":
    p1 = multiprocessing.Process(target=check_patient, args=(101,), name="Dr-Sara")
    p2 = multiprocessing.Process(target=check_patient, args=(102,), name="Dr-Ali")
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("All doctors finished!")
