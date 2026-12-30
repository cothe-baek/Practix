import java.util.*;

class Solution {
    public int solution(int n, int[] stations, int w) {
        List<Integer> spaces = new ArrayList<>();
        int answer = 0;
        int pos = 1;
        int space;
        
        for (int station : stations) {
            if (pos < station - w) {
                space = station - w - pos;
                answer += (space + 2*w) / (2*w + 1);
            }
            pos = station + w + 1;
        }
        if (pos <= n) {
            space = n - pos + 1;
            answer += (space + 2*w) / (2*w + 1);
        }
        

        return answer;
    }
}