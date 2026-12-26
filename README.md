# pdc-chapter03

Process-based parallelism in Python, using a hospital scenario.

| File | Hospital example |
|---|---|
| `spawn_process.py` | Treating patients in separate processes |
| `spawning_processes_nonamespaces.py` | Admitting patients with the spawn method |
| `myfunc.py` | Helper function for the file above |
| `name_process.py` | Named doctors |
| `background_process.py` | Heart monitor (daemon) |
| `run_background_process_with_nodaemon.py` | Lab report (non-daemon) |
| `kill_process.py` | Stopping a scan for an emergency |
| `process_subclass.py` | Nurse class |
| `communicating_queue.py` | Patient queue for two doctors |
| `communicating_with_pipe.py` | Reception to laboratory |
| `exchange_objects.py` | Sending a patient record |
| `shared_state.py` | Shared pharmacy stock |
| `synchronize_processes.py` | One operation theatre (Lock) |
| `processes_barrier.py` | Surgery team (Barrier) |
| `process_pool.py` | Calculating bills (Pool) |

## Run

```bash
python spawn_process.py
```
