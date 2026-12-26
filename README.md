# pdc-chapter4

MPI communication ideas shown with a hospital scenario.

These are plain Python **simulations**. They do not use MPI or mpi4py and do not create parallel processes.

| File | Hospital example |
|---|---|
| `helloworld_MPI.py` | Doctors say hello |
| `pointToPointCommunication.py` | Lab sends a report to one doctor |
| `deadLockProblems.py` | Two doctors waiting on each other |
| `broadcast.py` | Announcement to all wards |
| `scatter.py` | One patient per doctor |
| `gather.py` | Patient counts from wards |
| `alltoall.py` | Updates between departments |
| `reduction.py` | Total hospital bill |
| `virtualTopology.py` | Wards in a ring |

## Run

```bash
python broadcast.py
```
