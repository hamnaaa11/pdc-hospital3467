import multiprocessing


def give_medicine(pharmacy):
    pharmacy["medicine"] -= 2
    print(f"Medicine left: {pharmacy['medicine']}", flush=True)


if __name__ == "__main__":
    with multiprocessing.Manager() as manager:
        pharmacy = manager.dict({"medicine": 10})
        for _ in range(2):
            p = multiprocessing.Process(target=give_medicine, args=(pharmacy,))
            p.start()
            p.join()
        print("Final stock:", pharmacy["medicine"])
