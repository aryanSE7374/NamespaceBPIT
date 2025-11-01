#include <iostream>
#include <vector>

using namespace std;

/**
 * @brief Solves Problem D: The Gorakhpur Wedding
 * * Implements the Boyer-Moore Voting Algorithm to find the majority element.
 * Time Complexity: O(N), a single pass to find the candidate.
 * Space Complexity: O(1).
 */
int main() {
    // Optimize C++ IO operations
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    cin >> n;

    // Use long long for the candidate value as G_i can be 10^9
    long long candidate = -1;
    int count = 0;

    for (int i = 0; i < n; ++i) {
        long long gang_id;
        cin >> gang_id;

        if (count == 0) {
            // Start tracking a new candidate
            candidate = gang_id;
            count = 1;
        } else if (gang_id == candidate) {
            // Increment count for the current candidate
            count++;
        } else {
            // Decrement count as we found a different element
            count--;
        }
    }

    // As the problem guarantees a majority element exists,
    // the candidate at the end is the answer. No second pass needed.
    cout << candidate << "\n";

    return 0;
}
