import multiprocessing
import time


def monitor_patient():
    while True:
        print("Monitor: checking patient heartbeat...", flush=True)
        time.sleep(1)


if __name__ == "__main__":
    p = multiprocessing.Process(target=monitor_patient, name="Heart-Monitor", daemon=True)
    p.start()
    print("Doctor is doing the checkup...", flush=True)
    time.sleep(3)
    print("Checkup finished!")  # the daemon stops when the main program ends
