#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>

using namespace std;

/**
 * @brief Solves Problem B: Bablu's Gun Ledger
 * * Implements Kadane's Algorithm to find the maximum sum of a contiguous subarray.
 * Handles the "all negative" case correctly.
 * Time Complexity: O(N), a single pass through the array.
 * Space Complexity: O(1).
 */
int main() {
    // Optimize C++ IO operations
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    cin >> n;

    // We must use long long as the sum can be 10^5 * 10^9 = 10^14
    long long max_so_far = LLONG_MIN;
    long long current_max = 0;
    
    // This variable will track the largest single element,
    // which is the answer if all elements are negative.
    long long max_element = LLONG_MIN;

    for (int i = 0; i < n; ++i) {
        long long val;
        cin >> val;
        
        max_element = max(max_element, val);

        current_max = current_max + val;

        if (current_max < 0) {
            // Reset the current sum if it goes negative
            current_max = 0;
        }

        if (current_max > max_so_far) {
            // Update the overall maximum
            max_so_far = current_max;
        }
    }

    // If max_so_far is 0 (or less, though our logic resets to 0),
    // it means the largest sum was either 0 or all elements were negative.
    // In that case, the answer is the largest single element.
    if (max_so_far == 0) {
        cout << max_element << "\n";
    } else {
        cout << max_so_far << "\n";
    }

    return 0;
}
