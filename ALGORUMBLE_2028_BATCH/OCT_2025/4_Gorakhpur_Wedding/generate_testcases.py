import os
import random
import subprocess

# === CONFIGURATION ===
NUM_CASES = 60
INPUT_DIR = "input"
OUTPUT_DIR = "output"
MAX_N = 100000
MAX_G = 10**9

# === SAMPLE TEST CASES ===
SAMPLES = [
    ("7\n2 2 1 1 1 2 2\n", "2\n"),
    ("3\n3 1 3\n", "3\n")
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

    # === Use provided sample testcases for first 2 ===
    if i < len(SAMPLES):
        with open(input_path, "w") as f:
            f.write(SAMPLES[i][0])
        with open(output_path, "w") as f:
            f.write(SAMPLES[i][1])
        print(f"✅ Sample testcase {i:02} added")
        continue

    # === Random case generation for others ===
    if i < 10:
        N = random.randint(5, 15)
    elif i < 30:
        N = random.randint(100, 1000)
    elif i < 50:
        N = random.randint(1000, 50000)
    else:
        N = MAX_N  # last 10 are max-size or near max

    gang_ids = []

    # === Special edge cases for last 6 testcases ===
    if i == 54:
        # All goons belong to one gang
        gang_ids = [1] * N
    elif i == 55:
        # Dominant gang just above half threshold
        dominant = 999999999
        gang_ids = [dominant] * (N // 2 + 1) + [random.randint(1, MAX_G - 1) for _ in range(N // 2 - 1)]
        random.shuffle(gang_ids)
    elif i == 56:
        # Dominant gang with large random values mixed
        dominant = random.randint(1, MAX_G)
        gang_ids = [dominant] * (N // 2 + 5) + [random.randint(1, MAX_G) for _ in range(N // 2 - 5)]
        random.shuffle(gang_ids)
    elif i == 57:
        # Small numbers but still valid majority
        dominant = 1
        gang_ids = [dominant] * (N // 2 + 2) + [2] * (N // 2 - 2)
        random.shuffle(gang_ids)
    elif i == 58:
        # Very large values range with close differences
        dominant = MAX_G
        gang_ids = [dominant] * (N // 2 + 3) + [MAX_G - j for j in range(1, N // 2 - 2)]
        random.shuffle(gang_ids)
    elif i == 59:
        # Alternating pattern except one gang dominates at end
        dominant = 42
        half = N // 2
        gang_ids = [dominant if j % 2 == 0 else random.randint(1, MAX_G) for j in range(half)] + [dominant] * (half + 1)
        random.shuffle(gang_ids)
    else:
        # Regular randomized cases
        dominant = random.randint(1, MAX_G)
        other_values = [x for x in range(1, 20) if x != dominant]
        majority_count = N // 2 + random.randint(1, 10)
        gang_ids.extend([dominant] * majority_count)
        remaining = N - majority_count
        for _ in range(remaining):
            gang_ids.append(random.choice(other_values))
        random.shuffle(gang_ids)

    # --- Write input ---
    with open(input_path, "w") as f:
        f.write(f"{N}\n")
        f.write(" ".join(map(str, gang_ids)) + "\n")

    # --- Compute expected output using compiled solution ---
    with open(input_path, "r") as fin, open(output_path, "w") as fout:
        subprocess.run(["./solution"], stdin=fin, stdout=fout)

    print(f"✅ Testcase {i:02} generated ({N} goons)")

print("\n🎉 All 60 testcases successfully generated with special large edge cases at the end!")