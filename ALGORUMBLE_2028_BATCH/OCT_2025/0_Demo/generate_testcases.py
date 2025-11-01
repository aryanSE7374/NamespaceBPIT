import os
import random
import subprocess

# === CONFIGURATION ===
NUM_CASES = 60
INPUT_DIR = "input"
OUTPUT_DIR = "output"

# Constraints based on problem statement
MAX_N = 200000          # max number of scores
MIN_N = 1               # min number of scores
MIN_A = -10**9          # minimum possible score (can adjust)
MAX_A = 10**9           # maximum possible score

# === SETUP ===
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Compile the solution.cpp
print("🔧 Compiling solution.cpp...")
subprocess.run(["g++", "solution.cpp", "-o", "solution"], check=True)
print("✅ Compilation successful!\n")

# === TESTCASE GENERATION LOOP ===
for i in range(NUM_CASES):
    # Size of the array (small to large gradually)
    if i < 10:
        n = random.randint(2, 10)
    elif i < 30:
        n = random.randint(10, 1000)
    elif i < 50:
        n = random.randint(1000, 100000)
    else:
        n = random.randint(100000, MAX_N)

    # Generate random array
    arr = [random.randint(MIN_A, MAX_A) for _ in range(n)]

    # Write input file
    input_path = f"{INPUT_DIR}/input{i:02}.txt"
    with open(input_path, "w") as f_in:
        f_in.write(str(n) + "\n")
        f_in.write(" ".join(map(str, arr)) + "\n")

    # Generate output by running compiled C++ solution
    output_path = f"{OUTPUT_DIR}/output{i:02}.txt"
    with open(input_path, "r") as fin, open(output_path, "w") as fout:
        subprocess.run(["./solution"], stdin=fin, stdout=fout)

    print(f"✅ Testcase {i:02} generated ({n} elements)")

print("\n🎉 All testcases successfully generated!")