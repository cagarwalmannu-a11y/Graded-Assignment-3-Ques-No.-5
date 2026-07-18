import threading

class Counter:
    def __init__(self):
        self.value = 0
        self.lock = threading.Lock()

    def increment(self):
        with self.lock:
            self.value += 1

def worker(counter):
    for _ in range(100000):
        counter.increment()

def main():
    counter = Counter()
    threads = []
    for _ in range(2):
        thread = threading.Thread(target=worker, args=(counter,))
        thread.start()
        threads.append(thread)
    for thread in threads:
        thread.join()
    print("Final Counter Value:", counter.value)

if __name__ == "__main__":
    main()
