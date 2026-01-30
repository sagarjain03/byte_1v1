#include <iostream>
#include <string>
#include <algorithm>

using namespace std;

void solve() {
    int n, k;
    cin >> n >> k;
    string s;
    cin >> s;

    int sleep_count = 0;
    int cooldown = 0; // Represents how many subsequent classes we are forced to stay awake for

    for (int i = 0; i < n; ++i) {
        if (s[i] == '1') {
            // Important class: Must stay awake.
            // This triggers a fresh cooldown of k classes.
            // Even if we had previous cooldown remaining, this overrides it 
            // because we just attended a NEW important class.
            cooldown = k;
        } else {
            // Not an important class ('0')
            if (cooldown > 0) {
                // We are forced to stay awake due to a previous '1'
                cooldown--;
            } else {
                // No constraints, we can sleep!
                sleep_count++;
            }
        }
    }

    cout << sleep_count << endl;
}

int main() {
    // Fast I/O
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int t;
    cin >> t;
    while (t--) {
        solve();
    }
    return 0;
}