#include <bits/stdc++.h>
#include <atcoder/all>
using namespace std;
using namespace atcoder;
using ll = long long;

template <typename T = ll> vector<T> in(int n) { vector<T> v(n); for (auto &x : v) cin >> x; return v; }
template <typename T = ll> vector<vector<T>> in(int h, int w) { vector<vector<T>> v(h, vector<T>(w)); for (auto &r : v) for (auto &x : r) cin >> x; return v; }
template <typename T> ll sum(const vector<T> &v) { return accumulate(v.begin(), v.end(), 0LL); }
template <typename T> void uniq_all(vector<T> &v) { sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end()); }
template <typename T> void print_v(const vector<T> &v) { for (int i = 0; i < (int)v.size(); i++) cout << v[i] << (i + 1 == (int)v.size() ? "" : " "); cout << '\n'; }
void YesNo(bool b) { cout << (b ? "Yes" : "No") << '\n'; }

int main() {
  cin.tie(nullptr);
  ios::sync_with_stdio(false);

  auto lst = in(3, 2);
  
  ll A = (lst[0][0] - lst[1][0]) * (lst[0][0] - lst[1][0]) + (lst[0][1] - lst[1][1]) * (lst[0][1] - lst[1][1]);
  ll B = (lst[1][0] - lst[2][0]) * (lst[1][0] - lst[2][0]) + (lst[1][1] - lst[2][1]) * (lst[1][1] - lst[2][1]);
  ll C = (lst[2][0] - lst[0][0]) * (lst[2][0] - lst[0][0]) + (lst[2][1] - lst[0][1]) * (lst[2][1] - lst[0][1]);
  
  bool F = false;
  if (A + B == C || B + C == A || C + A == B) {F = true;}
  YesNo(F);

  return 0;
}
