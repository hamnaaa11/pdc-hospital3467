import multiprocessing

from myfunc import admit_patient

if __name__ == "__main__":
    context = multiprocessing.get_context("spawn")
    processes = [context.Process(target=admit_patient, args=(i,)) for i in (101, 102, 103)]
    for p in processes:
        p.start()
    for p in processes:
        p.join()
    print("All patients admitted!")
