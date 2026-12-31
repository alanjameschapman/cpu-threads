"""Find a 7-digit password by trying every one, from 0000000 to 9999999.

    python3 guess.py 0        # use CPU 0
    python3 guess.py 0 1      # use CPUs 0 and 1, with half the list each

It always tries the whole list, so where the password is makes no difference to the time.

Linux counts each thread as a CPU. Run lscpu -e to see which core each one is on.
"""
import os
import sys
import time
from hashlib import sha256
from multiprocessing import Process

TOTAL = 10_000_000
# All we have is the scrambled password.
SCRAMBLED = "fe68a21fc76bba7b3a3d8e454eca8cd258de68fd08dddf035f23ddbdce6fc049"


def core_of(thread):
    """Ask Linux which core a thread is on."""
    with open(f"/sys/devices/system/cpu/cpu{thread}/topology/core_id") as file:
        return int(file.read())


def try_block(thread, first, last):
    """Stay on one thread and try every password from first to last."""
    os.sched_setaffinity(0, {thread})
    for number in range(first, last + 1):
        guess = f"{number:07d}"
        if sha256(guess.encode()).hexdigest() == SCRAMBLED:
            print(f"Thread {thread} found it: {guess}", flush=True)


def count(number, word):
    return f"{number} {word}" if number == 1 else f"{number} {word}s"


if __name__ == "__main__":
    threads = [int(number) for number in sys.argv[1:]]
    if not threads:
        sys.exit("Say which CPUs to use, for example: python3 guess.py 0 1")
    for thread in threads:
        if thread not in os.sched_getaffinity(0):
            sys.exit(f"There is no CPU {thread} here. Run lscpu -e to see the CPUs you have.")
    size = TOTAL // len(threads)
    blocks = []
    for i, thread in enumerate(threads):
        first = i * size
        last = TOTAL - 1 if thread == threads[-1] else first + size - 1
        print(f"Thread {thread} on core {core_of(thread)}: {first:07d} to {last:07d}", flush=True)
        blocks.append(Process(target=try_block, args=(thread, first, last)))

    start = time.perf_counter()
    for block in blocks:
        block.start()
    for block in blocks:
        block.join()
    seconds = time.perf_counter() - start

    cores = len({core_of(thread) for thread in threads})
    print(f"Tried all 10 million with {count(len(threads), 'thread')} on {count(cores, 'core')}: {seconds:.1f} seconds\n")
