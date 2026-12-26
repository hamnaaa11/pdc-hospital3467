import multiprocessing
import time


def prepare_surgery(member, seconds, barrier):
    print(f"{member} is getting ready", flush=True)
    time.sleep(seconds)
    print(f"{member} is waiting", flush=True)
    barrier.wait()
    print(f"{member} started the surgery", flush=True)


if __name__ == "__main__":
    barrier = multiprocessing.Barrier(3)
    team = ["Surgeon", "Anaesthetist", "Nurse"]
    processes = [
        multiprocessing.Process(target=prepare_surgery, args=(member, seconds, barrier))
        for seconds, member in enumerate(team, start=1)
    ]
    for p in processes:
        p.start()
    for p in processes:
        p.join()
    print("Surgery completed!")
