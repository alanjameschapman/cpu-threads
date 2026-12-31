"""How many leaked passwords are just 5 letters with 2027 on the end?

    python3 guess.py 0        # use CPU 0
    python3 guess.py 0 1      # use CPUs 0 and 1, with half the list each

leaked.txt holds 100 made-up passwords, scrambled. The only way to count the ones
we want is to try all 11.9 million, from aaaaa2027 to zzzzz2027.

Linux counts each thread as a CPU. Run lscpu -e to see which core each one is on.
"""
import os
import sys
import time
from hashlib import sha256
from itertools import product
from multiprocessing import Process, SimpleQueue
from string import ascii_lowercase as LETTERS

YEAR = "2027"
STARTS = [a + b for a in LETTERS for b in LETTERS]    # aa, ab, ac ... zz


def core_of(cpu):
    """Ask Linux which core a CPU is on."""
    with open(f"/sys/devices/system/cpu/cpu{cpu}/topology/core_id") as file:
        return int(file.read())


def try_block(cpu, starts, leaked, results):
    """Stay on one CPU, try every password in this block, and count the matches."""
    os.sched_setaffinity(0, {cpu})
    cracked = 0
    for start in starts:
        for a, b, c in product(LETTERS, repeat=3):
            password = start + a + b + c + YEAR
            if sha256(password.encode()).hexdigest() in leaked:
                cracked += 1
    results.put(cracked)


def count(number, word):
    return f"{number} {word}" if number == 1 else f"{number} {word}s"


if __name__ == "__main__":
    cpus = [int(number) for number in sys.argv[1:]]
    if not cpus:
        sys.exit("Say which CPUs to use, for example: python3 guess.py 0 1")
    for cpu in cpus:
        if cpu not in os.sched_getaffinity(0):
            sys.exit(f"There is no CPU {cpu} here. Run lscpu -e to see the CPUs you have.")
    with open("leaked.txt") as file:
        leaked = set(file.read().split())

    # Cut the list into equal blocks, one for each thread.
    results = SimpleQueue()
    threads = []
    for i, cpu in enumerate(cpus):
        block = STARTS[i * len(STARTS) // len(cpus):(i + 1) * len(STARTS) // len(cpus)]
        threads.append(Process(target=try_block, args=(cpu, block, leaked, results)))

    start = time.perf_counter()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    seconds = time.perf_counter() - start

    cracked = sum(results.get() for _ in threads)
    cores = len({core_of(cpu) for cpu in cpus})
    print(f"{count(len(cpus), 'thread')} on {count(cores, 'core')}: "
          f"cracked {cracked} of {len(leaked)} in {seconds:.1f} seconds")
