#include <bits/stdc++.h>

using namespace std;

int time_to_ms(const string& time) {
    int h = stoi(time.substr(0, 2));
    int m = stoi(time.substr(3, 2));
    int s = stoi(time.substr(6, 2));
    int ms = stoi(time.substr(9, 3));
    
    return (h*3600 + m*60 + s) * 1000 + ms;
}

int duration_to_ms(const string& duration) {
    return (int)round(stod(duration) * 1000);
}

int solution(vector<string> lines) {
    int answer = 0;
    string date, time, duration;
    int t, d, mx_t;
    
    vector<array<int, 2>> runs;
    // vector<int> starts;
    // vector<int> ends;
    
    for (string line : lines) {
        stringstream ss(line);
        
        ss >> date >> time >> duration;
        t = time_to_ms(time);
        d = duration_to_ms(duration);
        
        runs.push_back({t - d + 1, t});
        // runs.push_back({t - d + 1, -1});
        // starts.push_back(t-d+1);
        // ends.push_back(t);
    }
    
    sort(runs.begin(), runs.end());
    
    // for (const array<int, 2>& run : runs) cout << run[0] << " " << run[1] << "\n";
    
    for (const auto& [a, b] : runs) {
        int acnt = 0;
        int bcnt = 0;
        for (const auto& [c, d] : runs) {
            if (d >= a and a >= c-999) acnt += 1;
            if (d >= b and b >= c-999) bcnt += 1;
        }
        answer = max({answer, acnt, bcnt});
    }
    
    return answer;
}