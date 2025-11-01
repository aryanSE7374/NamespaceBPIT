import os
import random
import subprocess

# === CONFIGURATION ===
NUM_CASES = 60
INPUT_DIR = "input"
OUTPUT_DIR = "output"

# Constraints based on problem statement
MAX_N = 200000
MIN_N = 1
MIN_A = -10**9
MAX_A = 10**9

# === SETUP ===
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Compile the solution.cpp
print("🔧 Compiling solution.cpp...")
subprocess.run(["g++", "solution.cpp", "-O2", "-o", "solution"], check=True)
print("✅ Compilation successful!\n")

# === TESTCASE GENERATION LOOP ===
for i in range(NUM_CASES):
    if i == 56:
        # All equal elements, max size
        n = MAX_N
        val = random.randint(-1000, 1000)
        arr = [val] * n
        case_type = "All equal (MAX_N)"

    elif i == 57:
        # Single element repeated to fill MAX_N
        n = MAX_N
        arr = [random.randint(-1000, 1000)] * n
        case_type = "Single value repeated (MAX_N)"

    elif i == 58:
        # Two distinct values alternating
        n = MAX_N
        a, b = random.sample(range(-1000, 1001), 2)
        arr = [a if j % 2 == 0 else b for j in range(n)]
        case_type = "Two distinct alternating (MAX_N)"

    elif i == 59:
        # Large random max array
        n = MAX_N
        arr = [random.randint(MIN_A, MAX_A) for _ in range(n)]
        case_type = "Large random (MAX_N)"

    else:
        # Regular randomized cases
        if i < 10:
            n = random.randint(2, 10)
        elif i < 30:
            n = random.randint(10, 1000)
        elif i < 50:
            n = random.randint(1000, 100000)
        else:
            n = random.randint(100000, MAX_N)
        arr = [random.randint(MIN_A, MAX_A) for _ in range(n)]
        case_type = "Random"

    # Write input file
    input_path = f"{INPUT_DIR}/input{i:02}.txt"
    with open(input_path, "w") as f_in:
        f_in.write(str(n) + "\n")
        f_in.write(" ".join(map(str, arr)) + "\n")

    # Generate output using compiled C++ solution
    output_path = f"{OUTPUT_DIR}/output{i:02}.txt"
    with open(input_path, "r") as fin, open(output_path, "w") as fout:
        subprocess.run(["./solution"], stdin=fin, stdout=fout)

    print(f"✅ Testcase {i:02} generated ({case_type}, {n} elements)")

print("\n🎉 All testcases successfully generated!")