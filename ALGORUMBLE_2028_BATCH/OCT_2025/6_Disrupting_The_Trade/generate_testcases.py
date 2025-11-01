#!/usr/bin/env python3
"""
generate_testcases.py

Generates 62 testcases for Problem F (Disrupting The Trade).
- First 2 are the samples.
- Next ones are small → medium → large randomized.
- The last 30 testcases are strict HEAVY cases (N = MAX_N = 100000),
  with varied adversarial patterns (to break brute-force O(N*K) solutions).

Outputs:
- input/input00.txt ... input/input61.txt
- output/output00.txt ... output/output61.txt

Requires: compiled solution binary 'solution' (will compile solution.cpp automatically).
"""

import os
import random
import subprocess
import sys
from math import ceil

# ============================================
# Configuration
# ============================================
NUM_CASES = 62            # 0 .. 61
INPUT_DIR = "input"
OUTPUT_DIR = "output"
MAX_N = 100000
MAX_V = 100000           # max value in array (V_i)
SEED = 0                 # reproducibility

# Sample testcases (from statement)
SAMPLES = [
    ("9 3\n1 2 3 4 5 4 3 2 1\n", "13\n"),
    ("5 2\n1 1 1 1 1\n", "2\n")
]

# How many heavy testcases (strict large)
HEAVY_COUNT = 30
HEAVY_START = NUM_CASES - HEAVY_COUNT  # index where heavy cases begin

random.seed(SEED)

# Ensure folders exist
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Compile solution.cpp into ./solution
print("🔧 Compiling solution.cpp... (this must implement the optimal solution)")
try:
    subprocess.run(["g++", "-std=c++17", "-O2", "solution.cpp", "-o", "solution"], check=True)
except subprocess.CalledProcessError:
    print("❌ Compilation failed. Make sure solution.cpp exists and compiles.", file=sys.stderr)
    sys.exit(1)
print("✅ Compilation successful!\n")

def run_solution_and_write_output(input_path, output_path):
    """Run compiled solution with input_path and write output to output_path."""
    with open(input_path, "r") as fin, open(output_path, "w") as fout:
        subprocess.run(["./solution"], stdin=fin, stdout=fout, check=True)

def write_case(index, n, k, arr):
    """Write input file and compute expected output using compiled solution."""
    input_path = os.path.join(INPUT_DIR, f"input{index:02}.txt")
    output_path = os.path.join(OUTPUT_DIR, f"output{index:02}.txt")

    # Write input
    with open(input_path, "w") as f:
        f.write(f"{n} {k}\n")
        f.write(" ".join(map(str, arr)) + "\n")

    # Compute expected output using solution
    run_solution_and_write_output(input_path, output_path)

# ============================================
# Generate cases
# ============================================
print(f"Generating {NUM_CASES} test cases, with last {HEAVY_COUNT} heavy cases (N={MAX_N})...\n")

for i in range(NUM_CASES):
    # 1) Samples first
    if i < len(SAMPLES):
        in_text, out_text = SAMPLES[i]
        with open(os.path.join(INPUT_DIR, f"input{i:02}.txt"), "w") as fin:
            fin.write(in_text)
        with open(os.path.join(OUTPUT_DIR, f"output{i:02}.txt"), "w") as fout:
            fout.write(out_text)
        print(f"✅ Sample testcase {i:02} added")
        continue

    # 2) Determine N
    if i < 10:
        n = random.randint(5, 30)            # small
    elif i < 30:
        n = random.randint(100, 1000)        # medium
    elif i < HEAVY_START:
        n = random.randint(1000, 20000)      # large but not max
    else:
        n = MAX_N                             # heavy cases

    # 3) Default choose k variety (will be overridden for heavy patterns)
    # Choose K in a way that covers K=1, K=N, K~N/2 and random.
    if i % 7 == 0:
        k = 1
    elif i % 7 == 1:
        k = n
    elif i % 7 == 2:
        k = min(n, max(1, n // 2))
    elif i % 7 == 3:
        k = min(n, max(1, n // 3))
    else:
        k = random.randint(1, n)

    # 4) Compose arr based on case index and desired patterns
    arr = None

    # Special mid cases to ensure diversity
    if i == 10:
        # many small values with one big spike
        arr = [1] * n
        spike_indices = random.sample(range(n), max(1, n // 100))
        for idx in spike_indices:
            arr[idx] = MAX_V
    elif 11 <= i <= 14:
        # vary density of large values
        density = 0.01 * (i - 10)  # 0.01 -> 0.04
        arr = [MAX_V if random.random() < density else random.randint(1, 100) for _ in range(n)]
    elif i == 20:
        # mostly increasing then small tail
        arr = list(range(1, n + 1))
    elif i == 21:
        # mostly decreasing
        arr = list(range(n, 0, -1))
    elif i == 22:
        # plateau then spike
        arr = [MAX_V // 2] * (n - 10) + [MAX_V] * 10
    elif i == 23:
        # random uniform
        arr = [random.randint(1, MAX_V) for _ in range(n)]
    elif i == 24:
        # alternating pattern small/large
        arr = [MAX_V if j % 2 == 0 else 1 for j in range(n)]
    elif i == 25:
        # repetitive blocks
        block = [1] * 100 + [MAX_V] * 100
        arr = (block * ((n // len(block)) + 1))[:n]
    elif i == 26:
        # low variance
        base = random.randint(1, 1000)
        arr = [base + random.randint(0, 5) for _ in range(n)]
    elif i == 27:
        # pseudo sorted with some swaps
        arr = list(range(1, n + 1))
        for _ in range(min(1000, n // 10)):
            a = random.randrange(n)
            b = random.randrange(n)
            arr[a], arr[b] = arr[b], arr[a]
        arr.sort()  # ensure still sorted? Not necessary but leave as random
    elif i == 28:
        # many zeros-like small values (but constraints require >=1, so use 1)
        arr = [1] * n
    elif i == 29:
        # cluster of big values in middle
        arr = [random.randint(1, 100) for _ in range(n)]
        start = n // 3
        for j in range(start, start + (n // 10)):
            arr[j] = MAX_V
    elif i < HEAVY_START:
        # general random for other mid cases
        arr = [random.randint(1, MAX_V) for _ in range(n)]
    else:
        # HEAVY CASES (last 30): design adversarial patterns
        # heavy_index from 0..(HEAVY_COUNT-1)
        heavy_index = i - HEAVY_START

        # We'll craft 30 different heavy patterns:
        # 0: all equal (MAX_V), k = n//2
        # 1: all equal (MAX_V), k = n  (full window)
        # 2: alternating MAX_V / 1, k = n//2
        # 3: alternating with run-length 2, k = n//2+1
        # 4: random large, k = n-1 (near full)
        # 5: single huge block in middle length k (make sum maximal strip)
        # 6: small values except one big contiguous block
        # 7: increasing sequence, k = n//2
        # 8: decreasing sequence, k = n//2
        # 9: many small values with many spikes
        # 10..29: variations combining above with different k choices

        # define a few utility helpers
        def alt_pattern(n, v1, v2, stride=1):
            arr = []
            turn = 0
            for j in range(n):
                if (j // stride) % 2 == 0:
                    arr.append(v1)
                else:
                    arr.append(v2)
            return arr

        if heavy_index == 0:
            arr = [MAX_V] * n
            k = n // 2
        elif heavy_index == 1:
            arr = [MAX_V] * n
            k = n
        elif heavy_index == 2:
            arr = alt_pattern(n, MAX_V, 1, stride=1)
            k = n // 2
        elif heavy_index == 3:
            arr = alt_pattern(n, MAX_V, 1, stride=2)
            k = n // 2 + 1
        elif heavy_index == 4:
            arr = [random.randint(1, MAX_V) for _ in range(n)]
            k = n - 1
        elif heavy_index == 5:
            # make a contiguous block in middle of length n//10 with MAX_V, else 1
            arr = [1] * n
            start = n // 2 - (n // 20)
            for j in range(start, start + (n // 10)):
                arr[j] = MAX_V
            k = n // 10  # window exactly equals the big block
        elif heavy_index == 6:
            # small values but many spikes randomly spread
            arr = [1] * n
            for _ in range(n // 50):
                idx = random.randrange(n)
                arr[idx] = MAX_V
            k = n // 3
        elif heavy_index == 7:
            arr = list(range(1, n + 1))
            k = n // 2
        elif heavy_index == 8:
            arr = list(range(n, 0, -1))
            k = n // 2
        elif heavy_index == 9:
            # clusters of MAX_V at every 1000 positions
            arr = [1] * n
            for p in range(0, n, 1000):
                for j in range(p, min(p + 50, n)):
                    arr[j] = MAX_V
            k = 50000
        else:
            # Further variations: combine alt/blocks/random with various k
            pattern_type = heavy_index % 10
            if pattern_type == 0:
                arr = [MAX_V] * n
            elif pattern_type == 1:
                arr = [1] * n
            elif pattern_type == 2:
                arr = alt_pattern(n, MAX_V, 1, stride=3)
            elif pattern_type == 3:
                arr = [random.randint(1, MAX_V) for _ in range(n)]
                # create a long descending run at end
                for j in range(n - 2000, n):
                    arr[j] = MAX_V - (n - j)
            elif pattern_type == 4:
                arr = [random.randint(1, 1000) for _ in range(n)]
                # add a medium sized block of max values
                start = random.randint(0, n - 10000)
                for j in range(start, start + 10000):
                    arr[j] = MAX_V
            elif pattern_type == 5:
                arr = [MAX_V if (j % 100) < 30 else 1 for j in range(n)]
            elif pattern_type == 6:
                arr = [random.randint(MAX_V//2, MAX_V) for _ in range(n)]
            elif pattern_type == 7:
                arr = list(range(1, n + 1))
                random.shuffle(arr)
            elif pattern_type == 8:
                arr = [1] * n
                # sprinkle random medium numbers
                for _ in range(n // 10):
                    arr[random.randrange(n)] = random.randint(100, 10000)
            else:
                arr = [random.randint(1, MAX_V) for _ in range(n)]

            # choose k values that maximize brute cost
            if heavy_index % 3 == 0:
                k = n // 2
            elif heavy_index % 3 == 1:
                k = n - 1
            else:
                k = random.randint(n // 3, n)

    # Safety: ensure arr is set
    if arr is None:
        arr = [random.randint(1, MAX_V) for _ in range(n)]

    # Final safety adjustments: ensure 1 <= k <= n
    k = max(1, min(k, n))

    # Write and generate expected output
    try:
        write_case(i, n, k, arr)
    except Exception as e:
        print(f"❌ Error generating case {i:02}: {e}", file=sys.stderr)
        raise

    print(f"✅ Testcase {i:02} generated (N={n}, K={k})")

print("\n🎉 All testcases (0..61) generated. Last 30 are heavy adversarial cases.")