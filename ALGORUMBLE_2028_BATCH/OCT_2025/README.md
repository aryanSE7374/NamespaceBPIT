# AlgoRumble: The King of Mirzapur
Here is the complete problem set for AlgoRumble: The King of Mirzapur, with your reframed statements and my analysis of the expected complexities and corresponding constraints for test case design.

## BASE PROBLEMS

* Second Largest: GFG (https://www.geeksforgeeks.org/problems/second-largest3735/1)
* Max Subarray Sum: LeetCode (https://leetcode.com/problems/maximum-subarray/)
* Laser Beams: LeetCode (https://leetcode.com/problems/number-of-laser-beams-in-a-bank/description/)
* Majority Element: LeetCode (https://leetcode.com/problems/majority-element/description/)
* Two Sum II: LeetCode (https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/)
* Max Average Subarray: LeetCode (https://leetcode.com/problems/maximum-average-subarray-i/description/)
* K-th Path: Codeforces (https://codeforces.com/problemset/problem/1509/E)
* Frequency Subarray: Codeforces (https://codeforces.com/problemset/problem/1446/D1)

---

## Problem A: Guddu's Powerlifting

**Original Problem:** Second Largest Element

**Storyline Fit:** Guddu Pandit is known for his brute strength. In the local akhada (gym), everyone knows Guddu has the highest powerlifting score. Kaleen Bhaiya, always looking for talent, wants to know who the second strongest man in Mirzapur is. If everyone is equally strong or there's only one person, there's no clear runner-up.

### Problem Statement
In the annual powerlifting competition of Mirzapur, N participants have recorded their best lifts. Guddu's strength is legendary, but the real competition is for the second spot. You are given the lifting scores of all N participants. Your task is to find the score of the second strongest lifter. If no second strongest lifter exists (e.g., all have the same score, or there's only one participant), you should report -1.


### Input Format
* The first line contains an integer N, the number of participants.
* The second line contains N space-separated integers, A<sub>1</sub>, A<sub>2</sub>, ..., A<sub>N</sub>, representing the lifting score of each participant.

### Output Format
Print a single integer: the second largest score, or -1 if it does not exist.
### Constraints
* $1 \le N \le 10^5$
* $-10^9 \le A_i \le 10^9$
* The sum of N over all test cases will not exceed $5 \times 10^5$.

### Examples

**Sample 1**

**Input**
```
5
10 5 8 20 15

4
7 7 7 7

1
100

5
12 3 12 9 8
```

**Expected Output**

```
15
-1
-1
9

```

*Explanation:*  

* **Test Case 1:** The scores are `[10, 5, 8, 20, 15]`.  
  The highest score is **20**, and the second highest is **15**.  

* **Test Case 2:** The scores are `[7, 7, 7, 7]`.  
  Since all participants have the same score, there is **no second strongest lifter**, so output is `-1`.  

* **Test Case 3:** There is only one participant with a score of **100**.  
  A second place cannot be determined, so output is `-1`.  

* **Test Case 4:** The scores are `[12, 3, 12, 9, 8]`.  
  The highest score is **12**, and the next highest unique score is **9**, making it the second largest.  


### Complexity & Test Case Design

* **Expected Time Complexity:** $O(N)$ per test case.

* **Expected Space Complexity:** $O(1)$.

* **Test Case Strategy:** The solution requires a single pass to find the largest and second_largest elements.
    * Include cases with only one element ($N=1$).
    * Include cases with two distinct elements.
    * Include cases where all elements are the same (e.g., `[5, 5, 5]`).
    * Include cases where the largest is repeated (e.g., `[10, 5, 10, 8]`).
    * Include large test cases ($N=10^5$) to ensure linear time.

---

## Problem B: Bablu's Gun Ledger

**Original Problem:** Maximum Subarray Sum (Kadane's Algorithm)

**Storyline Fit:** Bablu Pandit, the brains of the operation, maintains the ledger for their gun business. The ledger is a sequence of daily transactions, where some days have high profits and others result in a loss. To plan their future strategy, Bablu wants to find the most profitable continuous period in their business history.

### Problem Statement
Bablu is analyzing the business ledger which contains N entries, one for each day. Each entry can be a positive integer (profit) or a negative integer (loss). He needs to find a contiguous stretch of days that had the highest possible total profit. If all days were losses, the best "profit" is the smallest loss (i.e., the largest negative number).

**Note:** The input contains multiple test cases.Each test case starts with N followed by N integers.

### Input Format
* The first line contains an integer N, the number of days.
* The second line contains N space-separated integers, A<sub>1</sub>, A<sub>2</sub>, ..., A<sub>N</sub>, representing the profit or loss for each day.

### Output Format
Print a single integer representing the maximum possible profit from any contiguous period.

### Constraints
* $1 \le N \le 10^5$
* $-10^9 \le A_i \le 10^9$
* The sum of N over all test cases will not exceed $5 \times 10^5$.

### Examples

**Sample 1**

**Input**
```
9
-2 1 -3 4 -1 2 1 -5 4

3
-5 -2 -3
```

**Expected Output**

```
6
-2
```

*Explanation:*  

* **Test Case 1:** The contiguous subarray [4, -1, 2, 1] has the largest sum of 6. 

* **Test Case 2:**  Since all transactions are losses, the "best" profit is the smallest loss, which is -2.
   



### Complexity & Test Case Design
* **Expected Time Complexity:** $O(N)$ per test case (using Kadane's Algorithm).
* **Expected Space Complexity:** $O(1)$.
* **Test Case Strategy:** An $O(N^2)$ brute-force solution (checking all subarrays) must TLE.
    * Include a case with all negative numbers (e.g., `[-5, -2, -3]`, ans: -2).
    * Include a case with all positive numbers (ans: sum of all).
    * A large case ($N=10^5$) will fail $O(N^2)$ solutions.
    * Ensure the answer fits in a 64-bit integer (long long). A sum of $10^5$ elements of value $10^9$ is $10^{14}$.

---

## Problem C: Munna's Mess-Up

**Original Problem:** 
Number of Laser Beams in a Bank


**Storyline Fit:** 
Munna Bhaiya, ever impulsive, has tried to establish a new, secret network to distribute his kattas (local guns) across Mirzapur. He's mapped out the city as a grid. Each row in the grid represents a street, and a '1' marks the location of a secret godown (warehouse) on that street.
However, in his haste, Munna has created a messy and inefficient system. His delivery agents follow a peculiar rule: a godown on one street can only establish a supply route to all godowns on the very next street that has godowns. They cannot skip over an active street to reach a farther one.
The total number of supply routes between two such streets is calculated by multiplying the number of godowns on the first street by the number of godowns on the second.


**Problem Statement:**

Bablu, seeing this logistical nightmare, needs to figure out the total number of redundant supply routes Munna has created. Your task is to help Bablu calculate this number.


<!-- ### Example:

*Consider the mirzapur_layout:*

* ["011001", // Street 0: 3 godowns
* "000000", // Street 1: 0 godowns (empty)
* "010100", // Street 2: 2 godowns
* "001000"] // Street 3: 1 godown

The first street with godowns is Street 0 (3 godowns).
The next street with godowns is Street 2 (2 godowns). The number of supply routes between them is 3 * 2 = 6.
After Street 2, the next street with godowns is Street 3 (1 godown). The number of supply routes between them is 2 * 1 = 2.
The total number of routes is 6 + 2 = 8. -->


### Input Format
* The first line contains two integers, R and C, the number of rows (streets) and columns in the grid.
* The next R lines each contain a binary string of length C, representing the layout of godowns in Mirzapur.

### Output Format
Print a single integer representing the total number of supply routes Munna has created.

### Constraints
* $1 \le R, C \le 500$
* Each character of the grid is either '0' or '1'.
* The total number of routes will fit in a 64-bit integer (long long).


### Examples

**Sample 1**


**Input**
```
4 6
011001
000000
010100
001000
```
**Expected Output**
```
8
```
*Explanation:*

The first row with godowns has 3. The next row with godowns is the third, which has 2. This adds $3 \times 2 = 6$ routes. The next row with godowns is the last, which has 1. This adds $2 \times 1 = 2$ routes. Total = $6 + 2 = 8$.

**Sample 2**

**Input**
```
3 5
00000
01010
00000
```
**Expected Output**
```
0
```
*Explanation:* 

There is only one row containing godowns, so no routes can be formed between different rows.

### Complexity & Test Case Design
* **Expected Time Complexity:** $O(R \times C)$ per test case.
* **Expected Space Complexity:** $O(1)$ (excluding input storage).
* **Test Case Strategy:**  
  The solution involves iterating through rows, counting '1's, and maintaining a `prev_count`.  
  * Test Case 3 (All connected): `["1", "1", "1"]` → Ans = $(1 \times 1) + (1 \times 1) = 2$.  
  * Test Case 4 (Max grid): A $500 \times 500$ grid → total operations $\approx 2.5 \times 10^5$, well within limits.


---


## Problem D: The Gorakhpur Wedding

**Original Problem:** Majority Element

**Storyline Fit:** 
The attack at the Gorakhpur wedding was pure chaos. Munna arrived with a large number of goons from various local gangs. After the incident, Kaleen Bhaiya wants to know which gang was primarily responsible. He believes the gang that had an overwhelming presence is the one to hold accountable.

### Problem Statement

You are given a list of N integers, where each integer is the ID of the gang a goon belongs to. Identify the ID of the dominant gang. A gang is dominant if it accounts for more than $\lfloor N / 2 \rfloor$ of the goons. You are guaranteed that such a gang always exists.

### Input Format

* The first line contains an integer N, the number of goons.
* The second line contains N space-separated integers,  G<sub>1</sub>, G<sub>2</sub>, ..., G<sub>N</sub>, representing the gang ID of each goon.

    <!-- * The first line contains an integer N, the number of goons.
    * The second line contains N space-separated integers, G<sub>1</sub>, G<sub>2</sub>, ..., G<sub>N</sub>, representing the gang ID of each goon. -->

### Output Format
Print the ID of the dominant gang.

### Constraints
* $1 \le N \le 10^5$
* $1 \le G_i \le 10^9$
* The sum of N over all test cases will not exceed $5 \times 10^5$.
* It is guaranteed that one dominant gang ID exists.

### Examples

**Sample 1**


**Input**
```
7
2 2 1 1 1 2 2
```
**Expected Output**
```
2
```
*Explanation:*

Gang 2 appears 4 times, which is more than ⌊ 7 / 2 ⌋ = 3.

**Sample 2**

**Input**
```
3
3 1 3
```
**Expected Output**
```
3
```
*Explanation:* 

Gang 3 appears 2 times, which is more than ⌊ 3 / 2 ⌋ = 1.

### Complexity & Test Case Design
* **Expected Time Complexity:** $O(N)$ (Boyer-Moore Voting) or $O(N \log N)$ (Sorting).
* **Expected Space Complexity:** $O(1)$ (Boyer-Moore) or $O(N)$ (Hash Map).
* **Test Case Strategy:** All listed solutions will pass.
    * Test simple cases: `[3, 1, 3]` (ans: 3), `[2, 2, 1, 1, 1, 2, 2]` (ans: 2).
    * Test large N ($N=10^5$) with large values ($G_i = 10^9$) to fail naive frequency arrays.
    * Test a large case where the dominant element appears only $N/2 + 1$ times.

---

## Problem E: Golu's Revenge Blueprint

**Original Problem:** Two Sum II - Input Array Is Sorted

**Storyline Fit:** 
After the tragedy at Gorakhpur, Golu Gupta meticulously plans her revenge. She has a list of potential allies, each with a specific "influence score." Her plan requires a perfect partnership: she needs to find exactly two allies whose combined influence score is equal to a target value K needed to execute a critical part of her blueprint.


### Problem Statement

Golu has a sorted list of N potential allies and their corresponding influence scores. She also has a target influence K. Determine if there exists a pair of allies in her list whose scores sum up to exactly K.

### Input Format
* The first line contains two integers, N (the number of allies) and K (the target influence).
* The second line contains N space-separated integers, S<sub>1</sub>, S<sub>2</sub>, ..., S<sub>N</sub>, representing the sorted influence scores of the allies.

    <!-- * The first line contains two integers, N and K.
    * The second line contains N sorted space-separated integers, S<sub>1</sub>, S<sub>2</sub>, ..., S<sub>N</sub>. -->

### Output Format
* Print "Yes" if such a pair exists, and "No" otherwise.

### Constraints
* $2 \le N \le 10^5$
* $1 \le S_i \le 10^9$
* $1 \le K \le 2 \times 10^9$
* The sum of N over all test cases will not exceed $5 \times 10^5$.

### Examples

**Sample 1**


**Input**
```
4 9
2 7 11 15
```
**Expected Output**
```
Yes
```
*Explanation:*

The allies with scores 2 and 7 sum up to K=9.

**Sample 2**

**Input**
```
4 8
1 2 3 4
```
**Expected Output**
```
No
```
*Explanation:* 

No two allies have scores that sum to 8.

### Complexity & Test Case Design
* **Expected Time Complexity:** $O(N)$ per test case (Two Pointers).
* **Expected Space Complexity:** $O(1)$.
* **Test Case Strategy:**  An $O(N^2)$ brute-force check of all pairs must TLE.
  * Include cases where the pair is at the ends, in the middle, and adjacent.


---

## Problem F: Disrupting The Trade

**Original Problem:** 

Maximum Average Subarray I (Fixed-Size Sliding Window)

**Storyline Fit:** 
Guddu and Golu decide to hit Kaleen Bhaiya where it hurts most: his opium trade. The opium is transported in a long convoy of N trucks, each carrying a different value of contraband. They have a small window of opportunity and can only attack a contiguous block of K trucks. To maximize the financial damage, they need to find the block of K trucks with the highest total value.


### Problem Statement

A convoy of N trucks is moving along a highway. You are given an array where the i-th element is the value of the goods in the i-th truck. Guddu's team can only raid K consecutive trucks at a time. Help them find the maximum total value of goods they can seize in a single raid.

### Input Format
* The first line contains two integers, N (the number of trucks) and K (the size of the raid).
* The second line contains N space-separated integers, V<sub>1</sub>, V<sub>2</sub>, ..., V<sub>N</sub> , representing the value in each truck.
    <!-- * The first line contains two integers, N and K.
    * The second line contains N space-separated integers, V<sub>1</sub>, V<sub>2</sub>, ..., V<sub>N</sub>. -->

### Output Format
Print the maximum total value that can be seized from K consecutive trucks.

### Constraints
* $1 \le K \le N \le 10^5$
* $1 \le V_i \le 10^5$
* The sum of N over all test cases will not exceed $5 \times 10^5$.

### Examples

**Sample 1**


**Input**
```
9 3
1 2 3 4 5 4 3 2 1
```
**Expected Output**
```
13
```
*Explanation:*

The convoy values are [1, 2, 3, 4, 5, 4, 3, 2, 1]. The possible 3-truck raids have sums:
* 1+2+3 = 6
* 2+3+4 = 9
* 3+4+5 = 12
* 4+5+4 = 13
* 5+4+3 = 12
* 4+3+2 = 9
* 3+2+1 = 6

The maximum value they can seize is 13.


### Complexity & Test Case Design
* **Expected Time Complexity:** $O(N)$ per test case (Sliding Window).
* **Expected Space Complexity:** $O(1)$.
* **Test Case Strategy:** An $O(N \times K)$ solution must TLE.
    * Include a TLE-killer test case: $N=10^5, K=50000$. The $O(N)$ solution is instant. $O(N \times K) \approx 5 \times 10^9$, which will TLE.
    * The max sum could be $10^5 \times 10^5 = 10^{10}$, so use a 64-bit integer (long long).

---

## Problem G: The Tyagi Twins' Deal

**Original Problem:**  Codeforces 1334E - Almost Sorted


**Storyline Fit:** 
The Tyagi twins are masters of logistics. For their new distribution network, they are designing a master convoy plan that visits N checkpoints, numbered 1 to N, exactly once. To maintain operational security and prevent ambushes, their drivers must follow a strict "forward-momentum" protocol.
The protocol is as follows: After visiting a checkpoint C, the driver can proceed to any checkpoint with a higher number. However, if they need to backtrack to a lower-numbered checkpoint, the only one they are allowed to visit immediately is C-1. Any other backward move (e.g., from C to C-2) is considered a major security breach and is forbidden.
Being meticulously paranoid, the twins have generated a list of every possible convoy plan that follows this protocol. They have sorted this massive list in lexicographical (numerical) order. For their most valuable shipment, they need to use the K-th plan from this master list.


### Problem Statement

A "secure" convoy plan is a permutation a of checkpoints 1, 2, ..., N that satisfies the condition $a_{i+1} \ge a_i - 1$ for all i from 1 to N-1.
Given the number of checkpoints N and an index K, your task is to determine the K-th lexicographically smallest secure convoy plan. If K is greater than the total number of secure plans, it's impossible to find.

### Input Format
* The input consists of a single line with two integers: N and K.

### Output Format
* Print a single line containing the K-th secure convoy plan, with numbers separated by spaces. If no such plan exists (i.e., K is too large), print -1.


### Constraints
* $1 \le N \le 60$
* $1 \le K \le 10^{18}$

### Example 

**Sample 1**

**Input**
```
3 3
```
**Expected Output**
```
2 1 3
```
*Explanation:*  For N=3, the complete list of 4 secure plans is: [1 2 3], [1 3 2], [2 1 3], [3 2 1]. The 3rd plan in this list is 2 1 3.

**Sample 2**

**Input**
```
6 5
```
**Expected Output**
```
1 2 4 3 5 6
```
*Explanation:*  This is the 5th plan in the lexicographically sorted list of all secure plans for N=6.

**Sample 3**

**Input**
```
3 5
```
**Expected Output**
```
-1
```
*Explanation:* For N=3, there are only 4 possible secure plans. The 5th plan does not exist.

### Complexity & Test Case Design

* **Expected Time Complexity:** 

$O(N)$

* **Expected Space Complexity:** 

$O(N)$ (to store and print the answer)

* **Test Case Strategy:**  The total number of "secure plans" of length N is $2^{N-1}$. The solution is a constructive approach. First, check if K is greater than $2^{N-1}$; if so, the answer is -1. Otherwise, the structure of the K-th permutation can be determined by the binary representation of K-1. The permutation is built from left to right by deciding the size of the next descending block of numbers. A '1' bit at a certain position in K-1 corresponds to creating a descending block, while a '0' bit corresponds to placing the next single number. The constraint $N \le 60$ is chosen because $2^{59}$ is close to the limit of a 64-bit integer (long long), which is necessary to handle K.


---

## Problem H: King of Mirzapur

**Original Problem:** CF 1446/D1 (Two Divisors)

**Storyline Fit:** The war for Mirzapur has reached its climax. The city is divided, with every street loyal to a specific gang. Guddu Pandit, in his final strategic push, needs to analyze the city's layout to find the largest possible contiguous territory where his influence is perfectly balanced against an opponent, creating the ideal battleground for a decisive confrontation.

### Problem Statement
The city is represented by an array A of length N, where each element A[i] denotes the gang controlling street i. Guddu wants to find the longest contiguous subarray of streets (a territory) that satisfies a specific condition: in that subarray, two different gangs are tied for having the highest frequency, and no other gang has a frequency higher than this tie.
Help Guddu find the length of the largest such battleground.


### Input Format
* The first line contains an integer N, the total number of streets in Mirzapur.
* The second line contains N space-separated integers,  A<sub>1</sub>, A<sub>2</sub>, ..., A<sub>N</sub>, representing the gang ID for each street.

### Output Format
* Print a single integer, the length of the longest such subarray. If no such subarray exists (e.g., [1, 1, 1]), print 0.

### Constraints
* $1 \le N \le 2000$
* $1 \le A_i \le N$

### Example 

**Sample 1**

**Input**
```
7
4 1 2 1 2 1 2
```
**Expected Output**
```
7
```
*Explanation:* In the subarray from index 1 to 6 [1, 2, 1, 2, 1, 2]:
* Frequency of 1: 3
* Frequency of 2: 3
* Frequency of 4: 1

The highest frequency is 3, and two gangs (1 and 2) are tied for it. The frequency of 4 is 1. This is a valid battleground of length 7.

**Sample 2**

**Input**
```
5
1 1 2 1 1
```
**Expected Output**
```
2
```
*Explanation:* The subarray [1, 1, 2, 1, 1] is invalid as gang 1 dominates. The subarray [1, 1, 2, 1] is invalid. The subarray [1, 2] has freq(1)=1 and freq(2)=1. This is a valid tie, and the length is 2. This is the longest possible.


### Complexity & Test Case Design
* **Expected Time Complexity:** $O(N^2)$.
* **Expected Space Complexity:** $O(N)$.
* **Test Case Strategy:** The $N=2000$ constraint is designed to pass $O(N^2)$ solutions and fail $O(N^3)$ solutions.
* An $O(N^3)$ solution (iterate all i, j, then iterate k from i to j to count) will TLE.
* The intended $O(N^2)$ solution: Fix the left endpoint i, iterate the right endpoint j, maintaining frequencies in a map/array as you expand the window, and check the condition at each step.
* Include a large random case N=2000 to confirm $O(N^2)$ performance.

