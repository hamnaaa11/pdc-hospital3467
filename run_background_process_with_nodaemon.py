import multiprocessing
import time


def prepare_report():
    print("Lab report started", flush=True)
    time.sleep(3)
    print("Lab report completed", flush=True)


if __name__ == "__main__":
    p = multiprocessing.Process(target=prepare_report, daemon=False)
    p.start()
    print("Main program finished its task", flush=True)
    p.join()
    print("All processing completed!")
