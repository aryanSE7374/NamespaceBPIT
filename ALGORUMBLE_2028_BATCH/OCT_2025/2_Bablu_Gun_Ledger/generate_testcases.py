import os
import random
import subprocess

# === CONFIGURATION ===
NUM_CASES = 60
INPUT_DIR = "input"
OUTPUT_DIR = "output"

# Constraints
MAX_N = 100000
MIN_N = 1
MIN_A = -10**9
MAX_A = 10**9

# === SETUP ===
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Compile the C++ solution
print("🔧 Compiling solution.cpp...")
subprocess.run(["g++", "solution.cpp", "-O2", "-std=c++17", "-o", "solution"], check=True)
print("✅ Compilation successful!\n")

# === TESTCASE GENERATION ===
for i in range(NUM_CASES):
    # --- CASE SELECTION STRATEGY ---
    if i == 0:
        # Small simple case (basic)
        n = 5
        arr = [1, 2, 3, -2, 5]
        case_type = "Simple small"
    elif i == 1:
        # All negative numbers
        n = 5
        arr = [-5, -2, -3, -10, -7]
        case_type = "All negative"
    elif i == 2:
        # All positive numbers
        n = 6
        arr = [1, 2, 3, 4, 5, 6]
        case_type = "All positive"
    elif i == 3:
        # Mix with zero
        n = 8
        arr = [0, -1, 2, 3, -4, 5, -2, 1]
        case_type = "Mixed with zeros"
    elif i == 4:
        # Alternating positive-negative
        n = 10
        arr = [(-1)**j * j for j in range(1, 11)]
        case_type = "Alternating signs"
    elif 5 <= i < 20:
        # Random medium size arrays (10–1000)
        n = random.randint(10, 1000)
        arr = [random.randint(MIN_A, MAX_A) for _ in range(n)]
        case_type = "Random medium"
    elif 20 <= i < 45:
        # Random large (1000–50000)
        n = random.randint(1000, 50000)
        arr = [random.randint(MIN_A, MAX_A) for _ in range(n)]
        case_type = "Random large"
    elif 45 <= i < 54:
        # Increasing sequence
        n = random.randint(1000, MAX_N)
        arr = list(range(1, n + 1))
        case_type = "Strictly increasing"
    elif 54 <= i < 60:
        # Large size — special edge cases
        n = MAX_N
        if i == 54:
            # All negatives
            arr = [random.randint(-10**9, -1) for _ in range(n)]
            case_type = "All negative (MAX_N)"
        elif i == 55:
            # All positives
            arr = [random.randint(1, 10**9) for _ in range(n)]
            case_type = "All positive (MAX_N)"
        elif i == 56:
            # Random large with mix of signs
            arr = [random.randint(MIN_A, MAX_A) for _ in range(n)]
            case_type = "Mixed random (MAX_N)"
        elif i == 57:
            # Many zeros with some spikes
            arr = [0] * n
            for j in range(0, n, n // 10):
                arr[j] = random.randint(-10**9, 10**9)
            case_type = "Mostly zeros (MAX_N)"
        elif i == 58:
            # Alternating signs (hard for Kadane)
            arr = [(-1)**j * random.randint(1, 1000000000) for j in range(n)]
            case_type = "Alternating signs (MAX_N)"
        elif i == 59:
            # Peak in the middle
            arr = [-1000] * n
            mid = n // 2
            for j in range(mid - 10, mid + 10):
                arr[j] = random.randint(1, 10**9)
            case_type = "Peak in middle (MAX_N)"
    else:
        # Default random fallback
        n = random.randint(10, 10000)
        arr = [random.randint(MIN_A, MAX_A) for _ in range(n)]
        case_type = "Random"

    # === WRITE INPUT FILE ===
    input_path = f"{INPUT_DIR}/input{i:02}.txt"
    with open(input_path, "w") as f_in:
        f_in.write(str(n) + "\n")
        f_in.write(" ".join(map(str, arr)) + "\n")

    # === RUN SOLUTION TO GENERATE OUTPUT ===
    output_path = f"{OUTPUT_DIR}/output{i:02}.txt"
    with open(input_path, "r") as fin, open(output_path, "w") as fout:
        subprocess.run(["./solution"], stdin=fin, stdout=fout)

    print(f"✅ Testcase {i:02} generated ({case_type}, N={n})")

print("\n🎉 All testcases successfully generated!")