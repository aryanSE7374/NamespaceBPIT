#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

/**
 * @brief Solves Problem E: Golu's Revenge Blueprint
 * * Implements the Two-Pointer technique on a sorted array.
 * Time Complexity: O(N), as each pointer moves at most N times.
 * Space Complexity: O(N) to store the vector, or O(1) if we don't count input.
 */
int main() {
    // Optimize C++ IO operations
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    long long k; // K can be 2 * 10^9
    cin >> n >> k;

    // S_i can be 10^9, so vector must be long long
    vector<long long> scores(n);
    for (int i = 0; i < n; ++i) {
        cin >> scores[i];
    }

    int left = 0;
    int right = n - 1;
    bool found = false;

    while (left < right) {
        long long current_sum = scores[left] + scores[right];

        if (current_sum == k) {
            found = true;
            break;
        } else if (current_sum < k) {
            // Sum is too small, need a larger number
            left++;
        } else {
            // Sum is too large, need a smaller number
            right--;
        }
    }

    if (found) {
        cout << "Yes\n";
    } else {
        cout << "No\n";
    }

    return 0;
}
