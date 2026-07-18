import sys

class Process:
    def __init__(self, id, arrival_time, burst_time):
        self.id = id
        self.arrival_time = arrival_time
        self.burst_time = burst_time

def fcfs(processes):
    # FCFS implementation
    waiting_time = 0
    turnaround_time = 0
    for process in processes:
        waiting_time += process.arrival_time
        turnaround_time += process.arrival_time + process.burst_time
    return waiting_time, turnaround_time

def sjf(processes):
    # SJF implementation
    processes.sort(key=lambda x: x.burst_time)
    waiting_time = 0
    turnaround_time = 0
    for process in processes:
        waiting_time += process.arrival_time
        turnaround_time += process.arrival_time + process.burst_time
    return waiting_time, turnaround_time

def round_robin(processes, time_quantum):
    # Round Robin implementation
    waiting_time = 0
    turnaround_time = 0
    # ...
    return waiting_time, turnaround_time

def main():
    processes = [
        Process(1, 0, 5),
        Process(2, 1, 3),
        Process(3, 2, 1),
        Process(4, 3, 2),
        Process(5, 4, 4)
    ]
    time_quantum = 2
    fcfs_waiting_time, fcfs_turnaround_time = fcfs(processes)
    sjf_waiting_time, sjf_turnaround_time = sjf(processes)
    rr_waiting_time, rr_turnaround_time = round_robin(processes, time_quantum)
    print("FCFS Waiting Time:", fcfs_waiting_time)
    print("FCFS Turnaround Time:", fcfs_turnaround_time)
    print("SJF Waiting Time:", sjf_waiting_time)
    print("SJF Turnaround Time:", sjf_turnaround_time)
    print("RR Waiting Time:", rr_waiting_time)
    print("RR Turnaround Time:", rr_turnaround_time)

if __name__ == "__main__":
    main()
