Here’s the exact C++ translation of your Python code, preserving the logic and using long long for ans as requested:

✅ C++ Version
#include <bits/stdc++.h>
using namespace std;

#define ll long long

ll solve(ll n, vector<ll>& arr) {
    map<ll, ll> freq;
    for (ll x : arr) {
        freq[x]++;
    }

    ll ans = 0;
    ll cnt = 0;
    vector<ll> unpaired;

    for (auto& [k, v] : freq) {
        ans += (v / 2) * 2 * k;
        cnt += (v / 2) * 2;
        if (v % 2 == 1) {
            unpaired.push_back(k);
        }
    }

    if (ans == 0) return 0;

    sort(unpaired.rbegin(), unpaired.rend());

    for (int i = 1; i < unpaired.size(); ++i) {
        ll u = unpaired[i];
        ll v = unpaired[i - 1];
        if ((v - u) < ans) {
            cnt += 2;
            ans += (u + v);
            return ans;
        }
    }

    for (ll u : unpaired) {
        if (u < ans) {
            cnt += 1;
            ans += u;
            return ans;
        }
    }

    if (cnt <= 2) return 0;
    return ans;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    ll t;
    cin >> t;
    while (t--) {
        ll n;
        cin >> n;
        vector<ll> arr(n);
        for (ll i = 0; i < n; ++i) {
            cin >> arr[i];
        }
        cout << solve(n, arr) << '\n';
    }

    return 0;
}



