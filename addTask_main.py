import addTask

if __name__ == "__main__":
    result = addTask.add.delay(2000, 3500)
    print("Billing task submitted. Task ID:", result.id)
