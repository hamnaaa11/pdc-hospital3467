import multiprocessing


def reception(conn):
    conn.send([101, 102, 103])
    conn.close()


def laboratory(conn):
    for patient in conn.recv():
        print(f"Lab received patient: {patient}", flush=True)
    conn.close()


if __name__ == "__main__":
    lab_end, reception_end = multiprocessing.Pipe()
    p1 = multiprocessing.Process(target=reception, args=(reception_end,))
    p2 = multiprocessing.Process(target=laboratory, args=(lab_end,))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("Communication completed!")
