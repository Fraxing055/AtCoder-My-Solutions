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
template <typename T>
void dbg2(const vector<vector<T>> &v) {
  cerr << "-Debug-\n";
  for (const auto &r : v) {
    for (int i = 0; i < (int)r.size(); i++) {
      cerr << r[i] << (i + 1 == (int)r.size() ? "" : " ");
    }
  cerr << '\n';
  }
}


int main() {
  cin.tie(nullptr);
  ios::sync_with_stdio(false);

  int H, W;
  cin >> H >> W;
  auto grid = in<char>(H, W);
  vector<vector<int>> anslst(H, vector<int>(W, 0));
  int count = 0;
  int start = -1;
  
  for (int i=0; i<H; ++i) {
    for (int j=0; j<W; ++j) {
      if (grid[i][j] == '.') {
        count++;
        start = (start == -1 ? j : start);
      } else {
        if (count == 0) {continue;}
        for (int k=start; k<j; ++k) {
          anslst[i][k] += count;
        }
        count = 0;
        start = -1;
      }
    }
    if (count != 0) {
      for (int k=start; k<W; ++k) {
        anslst[i][k] += count;
      }
    }
    count = 0;
    start = -1;
  }
  dbg2(anslst);
  
  for (int i=0; i<W; ++i) {
    for (int j=0; j<H; ++j) {
      if (grid[j][i] == '.') {
        count++;
        start = (start == -1 ? j : start);
      } else {
        if (count == 0) {continue;}
        for (int k=start; k<j; ++k) {
          anslst[k][i] += count;
        }
        count = 0;
        start = -1;
      }
    }
    if (count != 0) {
      for (int k=start; k<H; ++k) {
        anslst[k][i] += count;
      }
    }
    count = 0;
    start = -1;
  }
  dbg2(anslst);
  
  int ans = 0;
  for (int i=0; i<H; ++i) {
    for (int j=0; j<W; ++j) {
      ans = max(ans, anslst[i][j]);
    }
  }
  cout << ans - 1 << '\n';
  return 0;
}
