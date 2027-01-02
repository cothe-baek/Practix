#include <string>
#include <vector>
#include <sstream>
#include <iostream>
#include <unordered_map>
#include <map>
#include <algorithm>
#include <cctype>

using namespace std;

unordered_map<string, string> cond_map = {
    {"-", "0"},
    {"cpp", "1"}, {"java", "2"}, {"python", "3"},
    {"backend", "1"}, {"frontend", "2"},
    {"junior", "1"}, {"senior", "2"},
    {"chicken", "1"}, {"pizza", "2"}
};

void print(const vector<string>& v) {
    for (const string& s : v) cout << s << ' ';
    cout << endl;
}

void print_map(const unordered_map<string, vector<int>>& m) {
    map<string, vector<int>> sorted_m(m.begin(), m.end());
    for (const auto& [key, val] : sorted_m) {
        cout << key << ":";
        for (int x : val) cout << " " << x;
        cout << endl;
    }
}

void dfs(int n, string cur, vector<string>& conds, const vector<string>& words) {
    
    if (n == 4) {
        conds.push_back(cur);
        return;
    }
    
    dfs(n+1, cur+cond_map[words[n]], conds, words);
    dfs(n+1, cur+"0", conds, words);
}

bool is_number(const string& s) {
    if (s.empty()) return false;
    for (char c : s) {
        if (!isdigit((unsigned char) c)) return false;
    }
    return true;
}

vector<int> solution(vector<string> info, vector<string> query) {
    vector<int> answer;
    string lang; string job; string career; string food; int score;
    unordered_map<string, vector<int>> score_map;
    
    
    for (const string& line : info) {
        stringstream ss(line);
        ss >> lang >> job >> career >> food >> score;
        
        vector<string> words = {lang, job, career, food};
        vector<string> conds;
        
        dfs(0, "", conds, words);
        
        for (const string& s : conds) {
            score_map[s].push_back(score);
        }
    }
    
    for (auto& [k, v] : score_map) {
        sort(v.begin(), v.end());
    }
    // print_map(score_map);
    
    for (const string& line : query) {
        stringstream ss(line);
        string w;
        int score;
        string cond = "";
        while (ss >> w) {
            if (cond_map.count(w)) cond += cond_map[w];
            else if (is_number(w)) score = stoi(w);
        }
        
        // 점수 필터링해서 찾기
        const vector<int>& scores = score_map[cond];
        auto it = lower_bound(scores.begin(), scores.end(), score);
        int idx = it - scores.begin();
        int cnt = scores.end() - it;
        answer.push_back(cnt);
    }
    
    return answer;
}