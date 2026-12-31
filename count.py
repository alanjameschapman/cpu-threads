"""How many of the 100 million possible 8-digit passwords have 2027 in them?

    python3 count.py 0        # use CPU 0
    python3 count.py 0 1      # use CPUs 0 and 1, with half the passwords each

Linux counts each thread as a CPU. Run lscpu -e to see which core each one is on.
"""
import os
import sys
import time
from multiprocessing import Process, SimpleQueue

TOTAL = 100_000_000


def core_of(cpu):
    """Ask Linux which core a CPU is on."""
    with open(f"/sys/devices/system/cpu/cpu{cpu}/topology/core_id") as file:
        return int(file.read())


def check_block(cpu, first, last, results):
    """Stay on one CPU and check every password from first to last."""
    os.sched_setaffinity(0, {cpu})
    found = 0
    for number in range(first, last + 1):
        if "2027" in str(number):    # leading zeros can't change the answer
            found += 1
    results.put(found)


def count(number, word):
    return f"{number} {word}" if number == 1 else f"{number} {word}s"


if __name__ == "__main__":
    cpus = [int(number) for number in sys.argv[1:]]
    if not cpus:
        sys.exit("Say which CPUs to use, for example: python3 count.py 0 1")
    for cpu in cpus:
        if cpu not in os.sched_getaffinity(0):
            sys.exit(f"There is no CPU {cpu} here. Run lscpu -e to see the CPUs you have.")

    # Cut the passwords into equal blocks, one for each thread.
    results = SimpleQueue()
    threads = []
    for i, cpu in enumerate(cpus):
        first = i * TOTAL // len(cpus)
        last = (i + 1) * TOTAL // len(cpus) - 1
        threads.append(Process(target=check_block, args=(cpu, first, last, results)))

    start = time.perf_counter()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    seconds = time.perf_counter() - start

    found = sum(results.get() for _ in threads)
    cores = len({core_of(cpu) for cpu in cpus})
    print(f"{count(len(cpus), 'thread')} on {count(cores, 'core')}: "
          f"found {found:,} in {seconds:.1f} seconds")
