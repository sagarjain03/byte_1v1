#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        int n;
        cin >> n;
        vector<int> b(n);

        for (int i = 0; i < n; i++) {
            cin >> b[i];
        }

        sort(b.begin(), b.end());

        int ans = 0;
        for (int i = 0; i < n; i++) {
            ans = max(ans, min(b[i], n - i));
        }

        cout << ans << '\n';
    }

    return 0;
}
