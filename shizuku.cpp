#include <iostream>

using namespace std;

void solve() {
    int n;
    cin >> n;

    // If n is odd, no combination of 2 and 4 can create it.
    if (n % 2 != 0) {
        cout << 0 << endl;
    } else {
        // The number of solutions corresponds to the number of valid counts of cows.
        // Formula derived: floor(n / 4) + 1
        cout << (n / 4) + 1 << endl;
    }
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