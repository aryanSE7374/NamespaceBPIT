#include <iostream>
#include <string>
#include <vector>

using namespace std;

/**
 * @brief Solves Problem C: Munna's Mess-Up
 * * Iterates through each row, counts the '1's (godowns),
 * and multiplies with the count from the previous non-empty row.
 * Time Complexity: O(R * C), to iterate through the entire grid.
 * Space Complexity: O(1) (excluding input storage).
 */
int main() {
    // Optimize C++ IO operations
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);

    int r, c;
    cin >> r >> c;

    long long total_routes = 0;
    int prev_count = 0;

    for (int i = 0; i < r; ++i) {
        string row;
        cin >> row;

        int current_count = 0;
        for (char ch : row) {
            if (ch == '1') {
                current_count++;
            }
        }

        if (current_count > 0) {
            // We found a non-empty row. Add routes from the previous non-empty row.
            // (long long) cast is crucial to prevent integer overflow before addition.
            total_routes += (long long)prev_count * current_count;
            
            // Update the previous count to this row's count for the next iteration.
            prev_count = current_count;
        }
    }

    cout << total_routes << "\n";

    return 0;
}
