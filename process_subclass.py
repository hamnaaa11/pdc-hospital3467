import multiprocessing
import time


class Nurse(multiprocessing.Process):
    def __init__(self, patient_id):
        super().__init__()
        self.patient_id = patient_id

    def run(self):
        print(f"Nurse is treating patient {self.patient_id}", flush=True)
        time.sleep(2)
        print(f"Patient {self.patient_id} treated", flush=True)


if __name__ == "__main__":
    p1 = Nurse(101)
    p2 = Nurse(102)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("All patients treated!")
