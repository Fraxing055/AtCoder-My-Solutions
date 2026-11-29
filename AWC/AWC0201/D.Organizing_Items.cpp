#include <bits/stdc++.h>
#include <atcoder/all>
using namespace std;
using namespace atcoder;
using ll = long long;
using mint = modint998244353;

template <typename T = ll> vector<T> in(int n) { vector<T> v(n); for (auto &x : v) cin >> x; return v; }
template <typename T = ll> vector<vector<T>> in(int h, int w) { vector<vector<T>> v(h, vector<T>(w)); for (auto &r : v) for (auto &x : r) cin >> x; return v; }
template <typename T> ll sum(const vector<T> &v) { return accumulate(v.begin(), v.end(), 0LL); }
template <typename T> void uniq_all(vector<T> &v) { sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end()); }
template <typename T> void print_v(const vector<T> &v) { for (int i = 0; i < (int)v.size(); i++) cout << v[i] << (i + 1 == (int)v.size() ? "" : " "); cout << '\n'; }
void YesNo(bool b) { cout << (b ? "Yes" : "No") << '\n'; }

int main() {
  cin.tie(nullptr);
  ios::sync_with_stdio(false);
  
  int N, K, X;
  cin >> N >> K >> X;
  auto A = in(N);

  int total = sum(A);
  if (total < X) {
    cout << 0 << '\n';
    return 0;
  }
  int limit = total - X;
  
  vector<vector<mint>> dp(K + 1, vector<mint>(limit + 1, 0));
  dp[0][0] = 1;
  
  for (int i=0; i<N; i++) {
    vector<vector<mint>> ndp(K + 1, vector<mint>(limit + 1, 0));
    for (int j=0; j<=K; j++) {
      for (int s=0; s<=limit; s++) {
        if (dp[j][s].val() == 0) {continue;}
        ndp[j][s] += dp[j][s];
        if (j+1 <= K && s + A[i] <= limit) {ndp[j+1][s+A[i]] += dp[j][s];}
      }
    }
    swap(dp, ndp);
  }
  
  mint ans = 0;
  for (int i=0; i<= limit; i++) {
    ans += dp[K][i];
  }
  cout << ans.val() << '\n';

  return 0;
}
