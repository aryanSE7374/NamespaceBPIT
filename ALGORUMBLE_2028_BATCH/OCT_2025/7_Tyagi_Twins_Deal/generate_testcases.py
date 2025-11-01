import os
import random
import subprocess

# === CONFIGURATION ===
NUM_CASES = 60
INPUT_DIR = "input"
OUTPUT_DIR = "output"
MAX_N = 60
MAX_K = 10**18

# === SAMPLE TEST CASES ===
SAMPLES = [
    ("3 3 \n", "2 1 3 \n"),
    ("6 5 \n", "1 2 4 3 5 6 \n"),
    ("3 5 \n", "-1\n")
]

# === SETUP ===
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("🔧 Compiling solution.cpp...")
subprocess.run(["g++", "-std=c++17", "-O2", "solution.cpp", "-o", "solution"], check=True)
print("✅ Compilation successful!\n")

for i in range(NUM_CASES):
    input_path = f"{INPUT_DIR}/input{i:02}.txt"
    output_path = f"{OUTPUT_DIR}/output{i:02}.txt"

    if i < len(SAMPLES):
        # --- Add sample testcases first ---
        with open(input_path, "w") as f:
            f.write(SAMPLES[i][0])
        with open(output_path, "w") as f:
            f.write(SAMPLES[i][1])
        print(f"✅ Sample testcase {i:02} added")
        continue

    # === Randomized / Structured Cases ===
    if i < 10:
        # Small N (1–5)
        N = random.randint(1, 5)
    elif i < 30:
        # Medium N (6–30)
        N = random.randint(6, 30)
    elif i < 50:
        # Large N (31–59)
        N = random.randint(31, 59)
    else:
        # Max N = 60
        N = MAX_N

    # Total secure plans = 2^(N-1)
    total_plans = 1 << (N - 1) if N < 63 else MAX_K  # Avoid overflow
    if total_plans > MAX_K:
        total_plans = MAX_K

    # For half cases, choose valid K; for others, invalid (too large)
    if i % 2 == 0:
        K = random.randint(1, min(total_plans, MAX_K))
    else:
        K = total_plans + random.randint(1, 1000)

    # === Write input ===
    with open(input_path, "w") as f:
        f.write(f"{N} {K}\n")

    # === Generate output using solution ===
    with open(input_path, "r") as fin, open(output_path, "w") as fout:
        subprocess.run(["./solution"], stdin=fin, stdout=fout)

    print(f"✅ Testcase {i:02} generated (N={N}, K={K})")

print("\n🎉 All 60 testcases successfully generated!")