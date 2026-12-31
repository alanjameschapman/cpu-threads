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

2. Try 1 CPU, then 2, then 4.

   ```bash
   python3 guess.py 0
   python3 guess.py 0 1
   python3 guess.py 0 1 2 3
   ```

3. See which core each CPU is on. CPUs with the same number in the CORE column share a core.

   ```bash
   lscpu -e=CPU,CORE
   ```

4. Try 2 CPUs that share a core. On our server that was 0 and 2. Yours may be different, so check step 3.

   ```bash
   python3 guess.py 0 2
   ```

## What to expect

These are the results from a KodeBox server with 2 cores and 4 threads. Yours will differ.

| CPUs used | Threads and cores | Time |
| --- | --- | --- |
| 0 | 1 thread on 1 core | 11.0 seconds |
| 0 1 | 2 threads on 2 cores | 6.0 seconds |
| 0 2 | 2 threads on 1 core | 14.4 seconds |
| 0 1 2 3 | 4 threads on 2 cores | 7.1 seconds |

Linux counts every thread as a CPU, and many cloud servers sell each thread as a virtual CPU. Two threads on the same core share the parts that do the sums and the core's fast memory. This job is nearly all sums, so the second thread doesn't help. Jobs that spend time waiting for main memory can get faster with it.

## When you finish

If you used a cloud server, delete it, or stop it, so it does not keep using credits.
