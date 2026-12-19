import java.util.*;
class Solution {
    
    public int solution(int[] lst) {
        int answer = -1;
        int N = lst.length;
        int prv, n, nxt;
        
        int[] score = new int[N];
        int[] last = new int[N];
        
        for (int i = 0; i < N; i++) last[i] = -1;
        
        for (int i = 0; i < N; i++) {
            if (i > 0) {
                prv = lst[i-1];
            } else {
                prv = -1;
            }
            n = lst[i];
            if (i < N-1) {
                nxt = lst[i+1];
            } else {
                nxt = -1;
            }
            
            // System.out.println(i + " th idx " + " " + prv + " " + n + " " + nxt);
            if (prv != -1 && prv != n && last[n] != i-1) {
                score[n] += 2;
                // System.out.println("made with prv");
            }
            else if (nxt != -1 && nxt != n) {
                score[n] += 2;
                last[n] = i+1;
                // System.out.println("made with nxt");
            }
            // else {
            //     System.out.println("failed");
            // }
            // System.out.println(Arrays.toString(score));
            // System.out.println(Arrays.toString(last));    
        }
        
        for (int i = 0; i < N; i++) answer = Math.max(answer, score[i]);
        
        return answer;
    }
}