import multiprocessing
import time


def use_theatre(patient_id, lock):
    with lock:  # only one surgery at a time
        print(f"Surgery for patient {patient_id} started", flush=True)
        time.sleep(2)
        print(f"Surgery for patient {patient_id} completed", flush=True)


if __name__ == "__main__":
    lock = multiprocessing.Lock()
    p1 = multiprocessing.Process(target=use_theatre, args=(101, lock))
    p2 = multiprocessing.Process(target=use_theatre, args=(102, lock))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("All surgeries synchronized!")
