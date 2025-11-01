import os
import random
import subprocess

# === CONFIGURATION ===
NUM_CASES = 60
INPUT_DIR = "input"
OUTPUT_DIR = "output"
MAX_R = 500
MAX_C = 500

# === EXAMPLE TEST CASES ===
EXAMPLES = [
    """4 6
011001
000000
010100
001000
""",
    """3 5
00000
01010
00000
"""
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

    # === First 2 fixed example inputs ===
    if i < len(EXAMPLES):
        with open(input_path, "w") as f:
            f.write(EXAMPLES[i])
    else:
        # === Generate random inputs for others ===
        if i < 10:
            R = random.randint(1, 10)
            C = random.randint(1, 10)
        elif i < 30:
            R = random.randint(10, 100)
            C = random.randint(10, 100)
        elif i < 50:
            R = random.randint(100, 300)
            C = random.randint(100, 300)
        else:
            R = MAX_R
            C = MAX_C

        grid = []

        # --- Special patterns for last 4 ---
        if i == 56:
            grid = ["0" * C for _ in range(R)]  # all 0s
        elif i == 57:
            grid = ["1" * C for _ in range(R)]  # all 1s
        elif i == 58:
            grid = ["".join("1" if random.random() < 0.3 else "0" for _ in range(C)) for _ in range(R)]
        elif i == 59:
            grid = ["1" * C if r == R // 2 else "0" * C for r in range(R)]  # one active row
        else:
            density = 0.1 if i < 30 else 0.3 if i < 50 else 0.5
            for _ in range(R):
                grid.append("".join("1" if random.random() < density else "0" for _ in range(C)))

        with open(input_path, "w") as f:
            f.write(f"{R} {C}\n")
            f.write("\n".join(grid) + "\n")

    # === Generate outputs by running solution ===
    with open(input_path, "r") as fin, open(output_path, "w") as fout:
        subprocess.run(["./solution"], stdin=fin, stdout=fout)

    print(f"✅ Testcase {i:02} generated")

print("\n🎉 All 60 testcases successfully generated!")