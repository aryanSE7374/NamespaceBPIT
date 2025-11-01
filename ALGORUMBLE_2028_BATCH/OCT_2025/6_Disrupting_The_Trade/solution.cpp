#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>

using namespace std;

/**
 * @brief Solves Problem F: Disrupting The Trade
 * * Implements a fixed-size sliding window.
 * The sum can be 10^5 * 10^5 = 10^10, so must use long long.
 * Time Complexity: O(N), one pass to build the first window, one pass to slide.
 * Space Complexity: O(N) for vector, O(1) for algorithm.
 */
int main() {
    // Optimize C++ IO operations
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n, k;
    cin >> n >> k;

    vector<long long> v(n);
    for (int i = 0; i < n; ++i) {
        cin >> v[i];
    }

    // Calculate sum of the first window
    long long current_sum = 0;
    for (int i = 0; i < k; ++i) {
        current_sum += v[i];
    }

    long long max_sum = current_sum;

    // Slide the window from k to n-1
    for (int i = k; i < n; ++i) {
        // Add the new element entering the window
        // Subtract the element leaving the window
        current_sum += v[i] - v[i - k];
        
        // Update the maximum sum found
        max_sum = max(max_sum, current_sum);
    }

    cout << max_sum << "\n";

    return 0;
}
