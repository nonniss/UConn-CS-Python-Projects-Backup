# Alondra Martinez
# Round-Robin CPU Scheduler

"""
ROUND-ROBIN SCHEDULER: MATH PATTERNS
=====================================

YOUR TASK: Implement 6 simple formulas (most are one-liners!)
Then run the code to see the patterns.

Each TODO tells you exactly what formula to code.
"""

import math

# ============================================================
# CONFIGURATION (Don't change these)
# ============================================================

N = 4           # Number of processes
Q = 3           # Time quantum
BURST = 12      # Burst time for each process (same for all)


# ============================================================
# TODO: IMPLEMENT THESE FORMULAS
# ============================================================

def wait_per_round(n, q):
    # Apr 15: this one was pretty straightforward from the formula
    return (n - 1) * q

def total_wait_after_k_rounds(k, n, q):
    # Apr 15: all i have to do is just multiply k times the constant wait
    return k * (n - 1) * q

def wait_recurrence(k, n, q):
    # Apr 17: implemented using loop instead of recursion (more simpler)
    w = 0
    for i in range(1, k + 1):
        w += (n - 1) * q
    return w

def cpu_time_after_k_rounds(k, q):
    # Apr 15: direct formula
    return k * q

def completion_time(process_position, burst, n, q):
    # Apr 17: broke into steps to avoid confusion

    rounds_needed = math.ceil(burst / q)

    initial_wait = process_position * q

    between_round_wait = (rounds_needed - 1) * (n - 1) * q

    total_wait = initial_wait + between_round_wait

    return burst + total_wait

def average_wait_time(wait_times):
    # Apr 15: used built-in for sum and length
    return sum(wait_times) / len(wait_times)

# ============================================================
# OUTPUT CODE (Don't modify - this displays your results)
# ============================================================

def print_header(title):
    print("\n" + "-" * 60)
    print(title)
    print("-" * 60)


def run_demonstration():
    print("=" * 60)
    print("        ROUND-ROBIN SCHEDULER: MATH PATTERNS")
    print("=" * 60)
    print(f"\nConfiguration: {N} processes, quantum = {Q}, burst time = {BURST} each")
    
    # Formula 1: Wait per round
    print_header("FORMULA 1: Wait Time Per Round (Arithmetic Sequence)")
    w = wait_per_round(N, Q)
    if w is not None:
        print(f"wait_per_round = (N - 1) × Q = ({N} - 1) × {Q} = {w}")
        print(f"\nEach process waits {w} time units between turns.")
        print("This is CONSTANT - an arithmetic sequence!")
    else:
        print("[NOT IMPLEMENTED - complete wait_per_round()]")
    
    # Formula 2: Total wait after k rounds
    print_header("FORMULA 2: Total Wait After k Rounds (Summation)")
    print("Round k | Total Wait W(k) = k × (N-1) × Q")
    print("--------|----------------------------------")
    rounds_needed = math.ceil(BURST / Q)
    all_working = True
    for k in range(1, rounds_needed + 1):
        total = total_wait_after_k_rounds(k, N, Q)
        if total is not None:
            print(f"   {k}    |    {k} × {(N-1)*Q} = {total}")
        else:
            print(f"   {k}    |    [NOT IMPLEMENTED]")
            all_working = False
    if all_working and w is not None:
        print(f"\nPattern: W(k) = {(N-1)*Q}k (linear growth!)")
    
    # Formula 3: Recurrence relation
    print_header("FORMULA 3: Recurrence Relation")
    print("W(0) = 0")
    all_working = True
    prev = 0
    for k in range(1, rounds_needed + 1):
        curr = wait_recurrence(k, N, Q)
        if curr is not None:
            print(f"W({k}) = W({k-1}) + {(N-1)*Q} = {prev} + {(N-1)*Q} = {curr}")
            prev = curr
        else:
            print(f"W({k}) = [NOT IMPLEMENTED]")
            all_working = False
    if all_working:
        print(f"\nEach step adds (N-1) × Q = {(N-1)*Q}. This IS a recurrence relation!")
    
    # Formula 4: CPU time (Induction)
    print_header("FORMULA 4: CPU Time After k Rounds (Induction)")
    print("Round k | CPU Time = k × Q")
    print("--------|------------------")
    all_working = True
    for k in range(1, rounds_needed + 1):
        cpu = cpu_time_after_k_rounds(k, Q)
        if cpu is not None:
            print(f"   {k}    |    {k} × {Q} = {cpu}")
        else:
            print(f"   {k}    |    [NOT IMPLEMENTED]")
            all_working = False
    
    if all_working:
        print("\nALL processes get the same CPU time after each round.")
        print("This PROVES fairness by induction!")
        print(f"\n  Base case:    After round 1, each process has 1×Q = {Q} ✓")
        print("  Inductive:    If each has k×Q after round k,")
        print("                then each has k×Q + Q = (k+1)×Q after round k+1 ✓")
    
    # Formula 5 & 6: Completion times
    print_header("FORMULA 5 & 6: Completion Times and Average Wait")
    print("Process | Burst | Wait | Completion")
    print("--------|-------|------|------------")
    
    wait_times = []
    all_working = True
    
    for i in range(N):
        comp = completion_time(i, BURST, N, Q)
        if comp is not None:
            wait = comp - BURST
            wait_times.append(wait)
            print(f"   P{i+1}   |  {BURST:3} |  {wait:3} |    {comp}")
        else:
            print(f"   P{i+1}   |  {BURST:3} |  [NOT IMPLEMENTED]")
            all_working = False
    
    if all_working and len(wait_times) == N:
        avg = average_wait_time(wait_times)
        if avg is not None:
            print(f"\nAverage Wait Time = ({' + '.join(map(str, wait_times))}) / {N} = {avg}")
        else:
            print("\nAverage Wait Time = [NOT IMPLEMENTED]")


# ============================================================
# REFLECTION QUESTIONS
# ============================================================

"""
1. What is the common difference in the wait time sequence?

   YOUR ANSWER:
   The common difference is (N - 1) × Q, which is the amount of wait added each round.


2. What is the closed form for total wait W(k)?

   YOUR ANSWER:
   W(k) = k × (N - 1) × Q


3. Why is Round-Robin considered a "fair" scheduling algorithm?

   YOUR ANSWER:
   Each process gets exactly the same amount of CPU time (Q) every round, so no process is favored over another.


4. What happens to the system if we INCREASE the quantum Q?

   YOUR ANSWER:
   The wait time per round increases, but there are fewer context switches, so the system becomes less responsive but more efficient.


5. What happens to the system if we ADD more processes?

   YOUR ANSWER:
   The wait time per round increases because more processes must take turns, so each process waits longer before getting CPU time again.


6. BONUS: If you wanted to minimize average wait time, would you prefer a larger or 
smaller quantum? What's the trade-off?

   YOUR ANSWER:
   A smaller quantum helps reduce average wait time but increases context switching overhead. A larger quantum reduces switching overhead but increases wait time. This is the trade-off.

"""

# ============================================================================
# MAIN
# ============================================================================


if __name__ == "__main__":
    run_demonstration()