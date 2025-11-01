import os
import random
import subprocess

# === CONFIG ===
NUM_CASES = 60
INPUT_DIR = "input"
OUTPUT_DIR = "output"
MAX_N = 2000

# === SAMPLE TEST CASES ===
SAMPLES = [
    ("7\n4 1 2 1 2 1 2\n", "6\n"),
    ("5\n1 1 2 1 1\n", "2\n"),
]

# === SETUP ===
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("🚀 Compiling solution.cpp...")
subprocess.run(["g++", "-std=c++17", "-O2", "solution.cpp", "-o", "solution"], check=True)
print("✅ Compilation successful!\n")

for i in range(NUM_CASES):
    input_path = f"{INPUT_DIR}/input{i:02}.txt"
    output_path = f"{OUTPUT_DIR}/output{i:02}.txt"

    # ---- SAMPLE CASES ----
    if i < len(SAMPLES):
        with open(input_path, "w") as f:
            f.write(SAMPLES[i][0])
        with open(output_path, "w") as f:
            f.write(SAMPLES[i][1])
        print(f"✅ Sample {i:02} added")
        continue

    # ---- RANDOMIZED CASES ----
    if i < 12:
        N = random.randint(3, 10)
    elif i < 32:
        N = random.randint(20, 200)
    elif i < 52:
        N = random.randint(500, 1500)
    else:
        N = MAX_N  # max size

    A = [str(random.randint(1, N)) for _ in range(N)]

    # Slightly structured cases
    if i % 10 == 0:
        # Alternate repeating pattern
        gang1, gang2 = random.sample(range(1, N), 2)
        A = [str(gang1 if j % 2 == 0 else gang2) for j in range(N)]
    elif i % 15 == 0:
        # Dominant single gang with some disturbance
        main_gang = random.randint(1, N)
        A = [str(main_gang if random.random() < 0.8 else random.randint(1, N)) for _ in range(N)]

    # Write input
    with open(input_path, "w") as f:
        f.write(f"{N}\n{' '.join(A)}\n")

    # Generate output
    with open(input_path, "r") as fin, open(output_path, "w") as fout:
        subprocess.run(["./solution"], stdin=fin, stdout=fout)

    print(f"✅ Testcase {i:02} generated (N={N})")

print("\n🎉 All testcases successfully generated!")