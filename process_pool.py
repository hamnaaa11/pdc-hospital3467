import multiprocessing


def calculate_bill(days):
    return days * 5000


if __name__ == "__main__":
    with multiprocessing.Pool(processes=4) as pool:
        bills = pool.map(calculate_bill, range(1, 9))
    print("Patient bills:", bills)
    print("Total:", sum(bills))
