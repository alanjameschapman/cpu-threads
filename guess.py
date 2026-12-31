"""Count how many leaked passwords are just 7 digits, by trying every one.

    python3 guess.py 0        # use CPU 0
    python3 guess.py 0 1      # use CPUs 0 and 1, with half the list each

leaked.txt holds 100 made-up passwords, scrambled. Some of them aren't 7 digits,
so the only way to count the ones that are is to try all 10 million.

Linux counts each thread as a CPU. Run lscpu -e to see which core each one is on.
"""
import os
import sys
import time
from hashlib import sha256
from multiprocessing import Process, SimpleQueue

TOTAL = 10_000_000


def core_of(thread):
    """Ask Linux which core a thread is on."""
    with open(f"/sys/devices/system/cpu/cpu{thread}/topology/core_id") as file:
        return int(file.read())


def try_block(thread, first, last, leaked, results):
    """Stay on one thread, try every password from first to last, and count the matches."""
    os.sched_setaffinity(0, {thread})
    cracked = 0
    for number in range(first, last + 1):
        if sha256(f"{number:07d}".encode()).hexdigest() in leaked:
            cracked += 1
    print(f"Thread {thread} cracked {cracked}", flush=True)
    results.put(cracked)


def count(number, word):
    return f"{number} {word}" if number == 1 else f"{number} {word}s"


if __name__ == "__main__":
    threads = [int(number) for number in sys.argv[1:]]
    if not threads:
        sys.exit("Say which CPUs to use, for example: python3 guess.py 0 1")
    for thread in threads:
        if thread not in os.sched_getaffinity(0):
            sys.exit(f"There is no CPU {thread} here. Run lscpu -e to see the CPUs you have.")
    with open("leaked.txt") as file:
        leaked = set(file.read().split())

    size = TOTAL // len(threads)
    results = SimpleQueue()
    blocks = []
    for i, thread in enumerate(threads):
        first = i * size
        last = TOTAL - 1 if thread == threads[-1] else first + size - 1
        print(f"Thread {thread} on core {core_of(thread)}: {first:07d} to {last:07d}", flush=True)
        blocks.append(Process(target=try_block, args=(thread, first, last, leaked, results)))

    start = time.perf_counter()
    for block in blocks:
        block.start()
    for block in blocks:
        block.join()
    seconds = time.perf_counter() - start

    cracked = sum(results.get() for _ in blocks)
    cores = len({core_of(thread) for thread in threads})
    print(f"Cracked {cracked} of {len(leaked)} passwords")
    print(f"{count(len(threads), 'thread')} on {count(cores, 'core')}: {seconds:.1f} seconds\n")
