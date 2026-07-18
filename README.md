# Campus Connect Scheduling

## Scheduling Simulator
The scheduling simulator accepts a list of processes with arrival time and burst time, and computes waiting time, turnaround time, and average waiting time and turnaround time for FCFS, SJF, and Round Robin algorithms.

## Aging Trace

| Time | Process | Priority |
| --- | --- | --- |
| 0 | P1 | 1 |
| 1 | P1 | 2 |
| 2 | P2 | 1 |
| 3 | P1 | 3 |
| 4 | P2 | 2 |

Continuing higher-priority arrivals assumption: new processes with higher priority arrive every time unit.

## Deadlock Analysis
### Resource Allocation Graph
* R1 -> P1
* P1 -> R2
* R2 -> P2
* P2 -> R3
* R3 -> P3
* P3 -> R1

### Deadlock Conditions
* Mutual Exclusion: R1 is allocated to P1, and P1 is holding R1.
* Hold-and-Wait: P1 is holding R1 and waiting for R2.
* No Preemption: R1 cannot be preempted from P1.
* Circular Wait: P1 -> R2 -> P2 -> R3 -> P3 -> R1

### Edge to Remove
* P3 -> R1

### Prevention Strategy
* Impose Resource Ordering: limitation - may lead to inefficient resource utilization.
