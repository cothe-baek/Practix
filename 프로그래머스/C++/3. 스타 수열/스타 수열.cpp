#include <bits/stdc++.h>
using namespace std;

void print_map(const unordered_map<int, int>& m) {
    for (auto& [k, v] : m) {
        cout << k << ": " << v << "\n";
    }
}

int solution(vector<int> a) {
    int answer = 0;
    unordered_map<int, int> last;
    unordered_map<int, int> score;
    
    for (int i = 0; i < a.size(); i++) {
        int n = a[i];
        if (!last.count(n)) last[n] = -1;
        
        if (i > 0 and i-1 > last[n] and a[i-1] != n) {
            last[n] = i - 1;
            score[n] += 2;
        } else if (i < a.size() - 1 and i+1 > last[n] and a[i+1] != n) {
            last[n] = i + 1;
            score[n] += 2;
        }
    }
    
    
    for (auto& [k, v] : score) {
        answer = max(answer, v);
    }
    
    return answer;
}