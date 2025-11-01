#include <iostream>
#include <vector>
#include <string>
#include <algorithm> // for reverse

using namespace std;

/**
 * @brief Solves Problem G: The Tyagi Twins' Deal (New Version)
 * * This problem asks for the K-th lexicographically smallest "secure" permutation.
 * * A secure permutation is one where a[i+1] >= a[i] - 1.
 * * This condition means the permutation is formed by concatenating blocks of
 * consecutive, descending numbers.
 * * Example (N=5): [1] + [3 2] + [5 4]  -> [1 3 2 5 4]
 * * The total number of such permutations is 2^(N-1).
 * * The K-th permutation can be constructed by looking at the N-1 bits of K-1.
 * * A '0' bit at position i (from left) means we "break" the block after i.
 * * A '1' bit means we "continue" the block.
 *
 * Time Complexity: O(N)
 * - We loop from 1 to N. Each number is added to a vector once
 * and printed once. The total work for printing/reversing is O(N).
 * Space Complexity: O(N)
 * - In the worst case (K = 2^(N-1)), the 'block' vector
 * stores all N elements before being printed.
 */
int main() {
    // Optimize C++ IO operations
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    unsigned long long k;
    cin >> n >> k;

    // There are 2^(N-1) total secure plans.
    // We use (1ULL << (n - 1)) to force unsigned long long calculation
    // and prevent overflow, especially as n-1 can be up to 59.
    unsigned long long total_plans = (n == 1) ? 1 : (1ULL << (n - 1));

    if (k > total_plans) {
        cout << -1 << "\n";
        return 0;
    }

    // Convert K to 0-based indexing
    k--;

    vector<int> block;
    for (int i = 1; i <= n; ++i) {
        // Add the current number to the block
        block.push_back(i);

        bool is_break = false;
        if (i < n) {
            // Check the bit corresponding to the "gap" after number i
            // The gap after i=1 is bit N-2
            // The gap after i=2 is bit N-3
            // ...
            // The gap after i=N-1 is bit 0
            long long bit_pos = n - 1 - i;
            
            // If the bit is 0, we "break" the block here.
            if (((k >> bit_pos) & 1) == 0) {
                is_break = true;
            }
        }

        // We print the block if:
        // 1. A '0' bit told us to break (is_break = true)
        // 2. We are at the last number (i == n)
        if (is_break || i == n) {
            // Print the current block in reverse
            for (int j = block.size() - 1; j >= 0; --j) {
                cout << block[j] << " ";
            }
            // Clear the block for the next set
            block.clear();
        }
    }

    cout << "\n";
    return 0;
}

