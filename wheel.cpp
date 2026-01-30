#include <iostream>
#include <algorithm>

using namespace std;

void solve() {
    int l, a, b;
    cin >> l >> a >> b;

    int current = a;
    int max_prize = a;

    // Simulate the spins.
    // The sequence must repeat within 'l' steps because there are only 'l' unique positions.
    for (int i = 0; i < l; ++i) {
        current = (current + b) % l;
        
        // Update maximum prize found so far
        max_prize = max(max_prize, current);
        
        // Optimization: If we return to the start, the cycle is complete.
        if (current == a) {
            break;
        }
    }

    cout << max_prize << endl;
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