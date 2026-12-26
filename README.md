# pdc-chapter6

Distributed Python with a hospital scenario: Pyro4, sockets and Celery.

## Install

```bash
python -m pip install -r requirements.txt
```

## Pyro4: reception welcome
Use three terminals:
1. `python -m Pyro4.naming`
2. `python pyro_server.py`
3. `python pyro_client.py`

## Pyro4: patient file chain (Reception, Lab, Pharmacy)
With the name server running, start `server_chain_1.py`, `server_chain_2.py` and `server_chain_3.py` in separate terminals, then run `python client_chain.py`.

## Sockets: patient report
1. `python client.py` starts the server.
2. In a second terminal, `python client2.py` receives `mytext.txt`.

## Celery: billing task
Needs RabbitMQ running locally.
1. `celery -A addTask worker --loglevel=info --pool=solo`
2. In a second terminal, `python addTask_main.py`
