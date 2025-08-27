# 📚 Post-Contest Upsolve Code Notes

This repository contains upsolve solutions and analysis for various **Data Structures and Algorithms** problems.  
Each problem's analysis focuses on:

- Code logic  
- Time/space complexity  
- Edge cases  
- Trade-offs  

---

## 🔹 Problem #1: GCD of Odd and Even Sums (`gcdOfOddEvenSums`)

**Problem:**  
Given an integer `n`, find the greatest common divisor (GCD) of:  
- the sum of the first `n` odd numbers  
- the sum of the first `n` even numbers  

### Topics:
- Number Theory  
- Greatest Common Divisor (GCD)  
- Mathematical Series (Sum of arithmetic progressions)  

---

### ✅ Solution 1: Clear and Naive (Brute/Better Approach)
- Compute directly:  
  - Sum of first `n` odd numbers = `n²`  
  - Sum of first `n` even numbers = `n(n+1)`  
- Then apply **Euclidean Algorithm** for GCD.  

- **Time Complexity:** `O(log n)` (due to GCD calculation)  
- **Space Complexity:** `O(log n)` (recursion stack in GCD)  

---

### ✅ Solution 2: Observation-Based (Optimal Approach)
- Observation:  

gcd(n², n(n+1)) = n · gcd(n, n+1)

- Since `gcd(n, n+1) = 1`, final answer = **`n`**.  

- **Time Complexity:** `O(1)`  
- **Space Complexity:** `O(1)`  

---

### 📌 Notes:
- The optimal solution demonstrates how **number theory properties** can simplify a problem.  
- Recognizing patterns like **coprimality of consecutive integers** avoids unnecessary computation.  

---

## 🔹 Problem #2: Array Partitioning (`partitionArray`)

**Problem:**  
Given an array `nums` and integer `k`, check if it can be partitioned into `k` non-empty subarrays.  

**Implicit Constraint:**  
- Each partition must be of equal size `n/k`.  
- No element should appear more than `n/k` times.  

---

### Topics:
- Hash Maps / Frequency Counting  
- Array Properties  
- Basic Arithmetic / Divisibility Checks  

---

### ✅ Solution (Optimal Approach)
1. If `n % k != 0`, return **false** (equal partition not possible).  
2. Count frequency of elements using `unordered_map`.  
3. If any element occurs more than `n/k` times → return **false**.  
4. Otherwise, partitioning is possible.  

- **Time Complexity:** `O(N)`  
- **Space Complexity:** `O(M)` (where `M` = number of distinct elements, worst case `M=N`)  

---

### 📌 Notes:
- Exact partitioning rules matter.  
- The solution assumes:  
- **Equal-sized partitions**  
- **Each number appears at most once per partition**  

---

## 🔹 Problem #3: Max Value Transformation (`maxValue`)

**Problem:**  
Given an array `nums`, transform it into a new array `res` based on prefix maximums and suffix minimums.  

---

### Topics:
- Prefix Sums / Prefix Maximums  
- Suffix Minimums  
- Array Manipulation  
- Dynamic Programming (implicit)  
- Two-pass Algorithms  

---

### ✅ Solution (Optimal Approach)
1. Build `pre[i]` = prefix maximum from `nums[0..i]`.  
2. Build `suff[i]` = suffix minimum from `nums[i..n-1]`.  
3. Build result array:  
 - `res[n-1] = pre[n-1]`  
 - For each `i` from right to left:  
   - If `pre[i] > suff[i+1]` → `res[i] = res[i+1]`  
   - Else → `res[i] = pre[i]`  

- **Time Complexity:** `O(N)` (3 passes over the array)  
- **Space Complexity:** `O(N)` (for `pre`, `suff`, and `res`)  

---

### 📌 Notes:
- The tricky part is interpreting the condition `pre[i] > suff[i+1]`.  
- This drives whether the maximum **propagates forward** or stays local.  
- Testing with multiple examples is crucial for intuition.  

---

