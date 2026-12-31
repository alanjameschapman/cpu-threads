# Guess the password

A server that says it has 4 CPUs may only have 2 real cores. This script shows you what difference that makes. It is the script from a KodeKloud video about virtual CPUs.

It looks for a 7-digit password by trying every number from 0000000 to 9999999. You choose which CPUs it uses, and it gives each one an equal part of the list. It always tries all 10 million, even after it finds the password, so every run does the same amount of work.

## What you need

- A Linux machine with Python 3 and git. To see the full effect, it needs at least 2 cores that run 2 threads each. On KodeKloud, a KodeBox server from the **AI on GPU** template has that. The GPU isn't used.
- Nothing to install.

## Steps

1. Clone this repo and go into its folder.

   ```bash
   git clone https://github.com/alanjameschapman/cpu-threads
   cd cpu-threads
   ```

2. See which core each CPU is on. CPUs with the same number in the CORE column share a core.

   ```bash
   lscpu -e=CPU,CORE
   ```

   On our server, CPUs 0 and 2 share core 0, and CPUs 1 and 3 share core 1. If yours are different, change the numbers in step 3.

3. Before each run, guess whether it will be quicker or slower than the one before.

   ```bash
   python3 guess.py 0          # 1 thread on 1 core
   python3 guess.py 0 2        # 2 threads on 1 core
   python3 guess.py 0 1        # 2 threads on 2 cores
   python3 guess.py 0 1 2 3    # 4 threads on 2 cores
   ```

## What to expect

These are the results from a KodeBox server with 2 cores and 4 threads. Yours will differ.

| CPUs used | Threads and cores | Time |
| --- | --- | --- |
| 0 | 1 thread on 1 core | 11.0 seconds |
| 0 2 | 2 threads on 1 core | 12.0 seconds |
| 0 1 | 2 threads on 2 cores | 5.5 seconds |
| 0 1 2 3 | 4 threads on 2 cores | 6.0 seconds |

On another server of the same kind, 2 threads on 1 core took 14.4 seconds. It was still slower than 1 thread.

Linux counts every thread as a CPU, and many cloud servers sell each thread as a virtual CPU. Two threads on the same core share the parts that do the sums and the core's fast memory. This job is nearly all sums, so the second thread doesn't help. Jobs that spend time waiting for main memory can get faster with it.

## When you finish

If you used a cloud server, delete it, or stop it, so it does not keep using credits.
