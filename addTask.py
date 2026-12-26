from celery import Celery

app = Celery("addTask", broker="amqp://guest@localhost//")


@app.task
def add(consultation_fee, lab_fee):
    total = consultation_fee + lab_fee
    print(f"Patient bill: Rs {total}")
    return total
