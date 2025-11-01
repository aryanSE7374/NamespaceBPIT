#include <iostream>
#include <vector>
#include <climits>
#include <algorithm>

using namespace std;

/**
 * @brief Solves Problem A: Guddu's Powerlifting
 * * Finds the second largest element in an array.
 * Time Complexity: O(N), as we iterate through the array once.
 * Space Complexity: O(1), as we only use a few variables.
 */
int main() {
    // Optimize C++ IO operations
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int n;
    cin >> n;

    // Use long long for values, initializing to a value smaller than any constraint
    long long largest = INT_MIN;
    long long second_largest = INT_MIN;

    for (int i = 0; i < n; ++i) {
        long long score;
        cin >> score;

        if (score > largest) {
            // New largest found, existing largest becomes second largest
            second_largest = largest;
            largest = score;
        } else if (score > second_largest && score != largest) {
            // New second largest found
            second_largest = score;
        }
    }

    // Print the second largest, or -1 if it was never updated
    cout << second_largest << "\n";

    return 0;
}
