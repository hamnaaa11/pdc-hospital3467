import multiprocessing
import time


def routine_scan():
    while True:
        print("Routine scan running...", flush=True)
        time.sleep(1)


if __name__ == "__main__":
    p = multiprocessing.Process(target=routine_scan)
    p.start()
    time.sleep(3)
    print("Emergency! Stopping the routine scan...", flush=True)
    p.terminate()
    p.join()
    print("Scan stopped!")
