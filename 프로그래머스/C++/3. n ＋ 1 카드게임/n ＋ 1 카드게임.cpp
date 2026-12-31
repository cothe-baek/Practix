#include <string>
#include <vector>
#include <iostream>
#include <queue>
#include <unordered_map>
using namespace std;

void print(const string& title, const unordered_map<int, int>& m) {
    cout << title << ": ";
    for (auto& [k, v] : m) cout << k << "-" << v << ' ';
    cout << endl;
}

int solution(int coin, vector<int> cards) {
    int round = 0;
    int n = cards.size();
    /*
    Use coins as the ticket for solving the round
    3 groups: frees (can use freely) / draws (requires coin to us) / pairs
    -> 2 groups: hands (dict card:cost) / pairs (pq)
    for every new card draws, check if their pair card is in frees or draws
    if so:
        make the pair -> put the needed number of coins in pairs
        remove the pair maker card from frees or draws
    if not:
        put the card in draws group
    if usable pair exists, use the required coins and go to the next round
    if there are no pairs or not enough coins, game ends at the round
    
    */
    unordered_map<int, int> hands;
    priority_queue<int, vector<int>, greater<int>> pairs;
    
    for (int i = 0; i < n/3; i++) {
        int new_card = cards[i];
        
        if (hands.count(n+1 - new_card)) {
            pairs.push(0);
            // cout << new_card << " / " << n+1 - new_card << " pair made\n";
            hands.erase(n+1 - new_card);
        } else {
            hands[new_card] = 0;
        }
    }
    
    
    int card_idx = cards.size()/3;
    
    while (true) {
        round ++;
        if (card_idx >= cards.size()) break;
        // cout << "round " << round << ' ';
        for (int new_card : {cards[card_idx], cards[card_idx+1]}) {
            if (hands.count(n+1 - new_card)) {
                pairs.push(hands[n+1 - new_card] + 1);
                // cout << new_card << " / " << n+1 - new_card << " pair made\n";
                hands.erase(n+1 - new_card);
            } else {
                hands[new_card] = 1;
            }
        }
        card_idx += 2;
        
        // print("hands", hands);
        
        // solve the round
        // no pairs
        if (pairs.empty()) {
            // cout << "no pairs\n";
            break;
        }
        // yes pairs and enough coins
        else if (pairs.top() <= coin) {
            coin -= pairs.top();
            // cout << "pair with " << pairs.top() << " coins used\n";
            pairs.pop();
        }
        // pairs, but not enough coins
        else {
            // cout << "not enough coins\n";
            break;
        }
        
    }
    
    return round;
}