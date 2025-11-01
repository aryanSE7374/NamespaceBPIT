import os, random, subprocess

# === CONFIGURATION ===
NUM_CASES = 60
INPUT_DIR = "input"
OUTPUT_DIR = "output"
MAX_N = 100000
MAX_VAL = 10**9

SAMPLES = [
    ("4 9\n2 7 11 15\n", "Yes\n"),
    ("4 8\n1 2 3 4\n", "No\n"),
]

os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("🔧 Compiling solution.cpp ...")
subprocess.run(["g++", "-std=c++17", "-O2", "solution.cpp", "-o", "solution"], check=True)
print("✅ Compilation successful!\n")

def write_case(i, n, k, arr):
    with open(f"{INPUT_DIR}/input{i:02}.txt", "w") as f:
        f.write(f"{n} {k}\n")
        f.write(" ".join(map(str, arr)) + "\n")

    with open(f"{INPUT_DIR}/input{i:02}.txt") as fin, open(f"{OUTPUT_DIR}/output{i:02}.txt", "w") as fout:
        subprocess.run(["./solution"], stdin=fin, stdout=fout)

for i in range(NUM_CASES):
    if i < len(SAMPLES):
        with open(f"{INPUT_DIR}/input{i:02}.txt", "w") as f:
            f.write(SAMPLES[i][0])
        with open(f"{OUTPUT_DIR}/output{i:02}.txt", "w") as f:
            f.write(SAMPLES[i][1])
        print(f"✅ Sample testcase {i:02}")
        continue

    # --- Randomized Cases ---
    if i < 10:
        N = random.randint(5, 15)
    elif i < 30:
        N = random.randint(100, 1000)
    elif i < 50:
        N = random.randint(1000, 50000)
    else:
        N = random.randint(50000, MAX_N)

    arr = sorted(random.sample(range(1, MAX_VAL), N))
    K = random.randint(2, 2 * MAX_VAL - 1)

    # --- Edge-case overrides for last 6 ---
    if i == 54:  # all equal, K=2*val
        val = random.randint(1, 100)
        arr = [val] * MAX_N
        K = val * 2
    elif i == 55:  # all equal, K not matching
        val = random.randint(1, 100)
        arr = [val] * MAX_N
        K = val * 2 + 1
    elif i == 56:  # min+max = K
        arr = [1] + [random.randint(2, MAX_VAL - 1) for _ in range(MAX_N - 2)] + [MAX_VAL]
        arr.sort()
        K = arr[0] + arr[-1]
    elif i == 57:  # adjacent pair forms K
        arr = list(range(1, MAX_N + 1))
        K = arr[50000] + arr[50001]
    elif i == 58:  # large, no pair possible
        arr = list(range(1, MAX_N + 1))
        K = 1  # less than smallest possible sum
    elif i == 59:  # large, pair in middle
        arr = list(range(1, MAX_N + 1))
        K = arr[MAX_N // 2] + arr[MAX_N // 2 + 1]
    else:
        arr.sort()

    write_case(i, len(arr), K, arr)
    print(f"✅ Testcase {i:02} generated ({len(arr)} numbers)")

print("\n🎉 All 60 testcases successfully generated with edge coverage!")