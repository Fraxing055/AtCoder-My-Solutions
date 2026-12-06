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
void to_lower(string &s) { for (char &c : s) c = tolower((unsigned char)c); }
void to_upper(string &s) { for (char &c : s) c = toupper((unsigned char)c); }



int main() {
  cin.tie(nullptr);
  ios::sync_with_stdio(false);

  string S, T;
  cin >> S >> T;
  to_lower(T);
  
  int j = 0;
  bool F = false;
  
  for (int i=0; i<S.size(); ++i) {
    if (S[i] == T[j]) { j++; }
    if (j == 3) {
      F = true;
      break;
    }
    if (j == 2 && T[j] == 'x') {
      F = true;
      break;
    }
  }
  
  YesNo(F);
  

  return 0;
}
