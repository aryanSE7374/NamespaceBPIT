#include <iostream>
#include <vector>
#include <cstring> // For memset
#include <algorithm>

using namespace std;

/**
 * @brief Solves Problem H: King of Mirzapur
 * * Implements the intended O(N^2) solution.
 * Fix the left endpoint i, iterate the right endpoint j.
 * Maintain frequencies in the current window [i...j].
 * Check the tie condition at each step.
 * Time Complexity: O(N^2), as we have nested loops.
 * Space Complexity: O(N), for the frequency array.
 */
int main() {
    // Optimize C++ IO operations
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    cin >> n;

    vector<int> a(n);
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
    }

    int max_len = 0;

    // We need a frequency array of size n+1 because values are 1-indexed
    // and can go up to N.
    int freq[n + 1];

    // O(N^2) solution: Iterate over all possible subarrays
    for (int i = 0; i < n; ++i) {
        // Reset frequency array for each new starting point i
        memset(freq, 0, sizeof(freq));
        
        int max_freq = 0;
        int num_with_max_freq = 0;

        for (int j = i; j < n; ++j) {
            // Add the new element a[j] to the window
            int val = a[j];
            freq[val]++;

            // Update max_freq and num_with_max_freq
            if (freq[val] > max_freq) {
                max_freq = freq[val];
                num_with_max_freq = 1;
            } else if (freq[val] == max_freq) {
                num_with_max_freq++;
            }

            // Check the condition
            // We need at least two gangs tied for the max frequency
            if (num_with_max_freq >= 2) {
                max_len = max(max_len, j - i + 1);
            }
        }
    }

    cout << max_len << "\n";

    return 0;
}
