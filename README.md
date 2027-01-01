# How many passwords have 2027 in them?

A server that says it has 4 CPUs may only have 2 real cores. This script shows you what difference that makes. It is the script from a KodeKloud video about virtual CPUs.

It checks all 100 million possible 8-digit passwords, from 00000000 to 99999999, and counts the ones with 2027 in them. You choose which CPUs it uses, and it gives each one an equal part of the list. The answer is always 49,999. Only the time changes.

## What you need

- A Linux machine with Python 3 and git. To see the full effect, it needs at least 2 cores that run 2 threads each. On KodeKloud, a KodeBox server from the **AI on GPU** template has that. The GPU isn't used.
- Nothing to install.

## Steps

1. Clone this repo and go into its folder.

   ```bash
   git clone https://github.com/alanjameschapman/virtual-cpus
   cd virtual-cpus
   ```

2. See which core each CPU is on. CPUs with the same number in the CORE column share a core.

   ```bash
   lscpu -e=CPU,CORE
   ```

   On our server, CPUs 0 and 2 share core 0, and CPUs 1 and 3 share core 1. If yours are different, change the numbers in the next steps.

3. Before each run, guess whether it will be quicker or slower than the first one.

   ```bash
   python3 count.py 0          # 1 thread on 1 core
   python3 count.py 0 1        # 2 threads on 2 cores
   python3 count.py 0 2        # 2 threads on 1 core
   ```

4. Optional, and not in the video: try all 4 CPUs.

   ```bash
   python3 count.py 0 1 2 3    # 4 threads on 2 cores
   ```

## What to expect

These are the results from a KodeBox server with 2 cores and 4 threads. Each time is the middle one of 3 runs. Yours will differ.

| CPUs used | Threads and cores | Time |
| --- | --- | --- |
| 0 | 1 thread on 1 core | 14.1 seconds |
| 0 1 | 2 threads on 2 cores | 7.1 seconds |
| 0 2 | 2 threads on 1 core | 15.4 seconds |
| 0 1 2 3 | 4 threads on 2 cores | 7.7 seconds |

Linux counts every thread as a CPU, and many cloud servers sell each thread as a virtual CPU. Two threads on the same core share the parts that do the sums and the core's fast memory. This job is nearly all sums, so the second thread doesn't help. Jobs that spend time waiting for main memory can get faster with it.

**Why 49,999?** 2027 can start in 5 places in an 8-digit password, and the other 4 digits can be anything, which makes 5 x 10,000 = 50,000. But 20272027 has it twice, so it gets counted twice in that sum.

## When you finish

If you used a cloud server, delete it, or stop it, so it does not keep using credits.
