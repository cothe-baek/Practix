import java.util.*;

class Solution {
    List<Long> numBans = new ArrayList<>();
    long N;
    
    // Arrays.sort(bans, (a, b) -> {
    //     if (a.length() != b.length()) return a.length() - b.length();
    //     return a.compareTo(b);
    // });
    
    public long toNum(String s) {
        long num = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            num = num * 26 + (c - 'a' + 1);
        }
        return num;
    }
    
    public String toSpell(long num) {
        String s = "";
        
        while (num > 0) {
            num--;
            long q = num / 26, r = num % 26;
            char c = (char) ('a' + r);
            s = c + s;
            num = q;
        }
        
        return s;
    }
    
    public String solution(long n, String[] bans) {
        String answer = "";
        
        for (String s : bans) {
            numBans.add(toNum(s));
        }
        
        Collections.sort(numBans);
        
        for (long num : numBans) {
            if (num <= n) n++;
            else break;
        }
        
        answer = toSpell(n);
        
        return answer;
    }
}