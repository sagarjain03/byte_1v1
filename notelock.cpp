#include <iostream>
#include <string>
#include <vector>

using namespace std;

void solve() {
    int n, k;
    cin >> n >> k;
    string s;
    cin >> s;

    int protected_count = 0;
    int last_one_idx = -1; // Initialize to -1 to indicate no '1' has been seen yet

    for (int i = 0; i < n; ++i) {
        if (s[i] == '1') {
            // Case 1: This is the first '1' found. 
            // It has no predecessor to protect it, so we MUST protect it.
            if (last_one_idx == -1) {
                protected_count++;
            }
            // Case 2: There was a previous '1', but it is too far away.
            // The protection range is k-1. If distance is >= k, it's unsafe.
            else {
                int distance = i - last_one_idx;
                if (distance >= k) {
                    protected_count++;
                }
            }

            // Always update the last seen '1' to the current index.
            // This '1' is now safe (either protected or saved by previous), 
            // so it acts as the new shield for future '1's.
            last_one_idx = i;
        }
    }

    cout << protected_count << endl;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int t;
    cin >> t;
    while (t--) {
        solve();
    }
    return 0;
}