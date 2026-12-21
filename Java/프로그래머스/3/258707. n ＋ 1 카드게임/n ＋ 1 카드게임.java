import java.util.*;

class Solution {
    public int solution(int coin, int[] cards) {
        int answer = 0;
        int N = cards.length;
        Set<Integer> discarded = new HashSet<>();
        Set<Integer> needs = new HashSet<>();
        PriorityQueue<int[]> coinUse = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        
        // Intial state
        for (int i = 0; i < N/3; i++) {
            if (needs.contains(N+1 - cards[i])) {
                needs.remove(N+1 - cards[i]);
                coinUse.add(new int[] {0, N+1 - cards[i], cards[i]});
            } else {
                needs.add(cards[i]);    
            }
        }
        System.out.println(Arrays.asList(needs));
        
        // Round starts
        int round = 0;
        for (int n = N/3; n < N+1; n += 2) {
            round += 1;
            // if (coin == 0) break;
            if (n == N) break;
            
            // int[] nxts = (needs.contains(cards[n])) ? new int[] {n, n+1} : new int[] {n+1, n};
            int[] nxts = new int[] {n, n+1};
            
            for (int i : nxts) {
                // If cur card makes a pair, use 1 coin
                if (needs.contains(N+1 - cards[i]) && coin > 0) {
                    // Use coin
                    needs.remove(N+1 - cards[i]);
                    coinUse.add(new int[] {1, N+1 - cards[i], cards[i]});
                }
                // If the pair is made with cur card and discarded card -> use 2 coins
                else if (discarded.contains(N+1 - cards[i]) && coin > 1) {
                    discarded.remove(N+1 - cards[i]);
                    coinUse.add(new int[] {2, N+1 - cards[i], cards[i]});
                }
                // add unnecessary cards to the discarded set
                else {
                    discarded.add(cards[i]);
                }
            }
            
            // System.out.println(round + " th round finished " + coin + " coins left");
            // System.out.println(Arrays.asList(needs));
            // System.out.println(Arrays.deepToString(coinUse.toArray()));
            // System.out.println(Arrays.asList(discarded) + "\n");
            
            if (coinUse.isEmpty()) break;
            if (coinUse.peek()[0] > coin) break;
            coin -= coinUse.poll()[0];
            
        }
        
        return round;
    }
}