import multiprocessing


def read_record(queue):
    patient = queue.get()
    print(f"Ward received: {patient}", flush=True)
    print(f"Admitting patient {patient['id']}", flush=True)


if __name__ == "__main__":
    queue = multiprocessing.Queue()
    p = multiprocessing.Process(target=read_record, args=(queue,))
    p.start()
    queue.put({"id": 101, "name": "Ayesha", "disease": "Fever"})
    p.join()
    print("Record transferred successfully!")
