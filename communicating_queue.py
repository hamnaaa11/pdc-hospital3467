import multiprocessing
import time


def doctor(queue):
    while True:
        patient = queue.get()
        if patient is None:  # no more patients
            break
        print(f"Doctor is seeing patient {patient}", flush=True)
        time.sleep(1)
        print(f"Patient {patient} checked", flush=True)


if __name__ == "__main__":
    queue = multiprocessing.Queue()
    for patient in [101, 102, 103, 104]:
        queue.put(patient)

    doctors = [multiprocessing.Process(target=doctor, args=(queue,)) for _ in range(2)]
    for d in doctors:
        queue.put(None)  # one stop signal for each doctor
        d.start()
    for d in doctors:
        d.join()
    print("All patients checked!")
