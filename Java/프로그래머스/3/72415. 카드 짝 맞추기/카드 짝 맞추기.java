import java.util.*;

class Solution {
    int[] di = {-1, 0, 1, 0};
    int[] dj = {0, -1, 0, 1};
    int N = 4;
    int answer = Integer.MAX_VALUE;
    boolean[][] v = new boolean[N][N];
    
    public boolean inRange(int r, int c) {
        return 0 <= r && r < N && 0 <= c && c < N;
    }
    
    public void dfs(int[][] arr, int r, int c, boolean foundOne, int curDist) {
        
        if (curDist >= answer) return;
        
        int tot = 0;
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                tot += arr[i][j];
            }
        }
        
        if (tot == arr[r][c]) {
            answer = curDist;
            return;
        }
        
        List<int[]> nxts = new ArrayList<>();
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                if (i == r && j == c) continue;
                if (foundOne && arr[i][j] == arr[r][c]) {
                    nxts.add(new int[] {i, j});
                }
                else if (!foundOne && arr[i][j] > 0) {
                    nxts.add(new int[] {i, j});
                }
            }
        }
        
        int tmp = arr[r][c];
        for (int[] nxt : nxts) {
            int ni = nxt[0], nj = nxt[1];
            int[][] narr = new int[N][];
            for (int i = 0; i < N; i++) narr[i] = arr[i];
            
            arr[r][c] = 0;
            v[r][c] = true;
            dfs(arr, ni, nj, !foundOne, curDist + bfs(narr, r, c, ni, nj) + 1);
            arr[r][c] = tmp;
            v[r][c] = false;
        }
        
    }
    
    public int solution(int[][] board, int r, int c) {
        
        if (board[r][c] > 0) {
            dfs(board, r, c, true, 1);
        } else {
            dfs(board, r, c, false, 0);
        }
            
        
        return answer;
    }
    

    public int bfs(int[][] arr, int si, int sj, int ei, int ej) {
        Queue<int[]> q = new ArrayDeque<>();
        int[][] v = new int[N][N];
        
        q.add(new int[] {si, sj});
        v[si][sj] = 1;
        
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int ci = cur[0], cj = cur[1];
            
            if (ci == ei && cj == ej) {
                return v[ci][cj] - 1;
            }
            
            // 상하좌우 이동
            for (int d = 0; d < 4; d++) {
                int ni = ci + di[d], nj = cj + dj[d];
                
                if (!inRange(ni, nj)) continue;
                if (v[ni][nj] > 0) continue;
                
                q.add(new int[] {ni, nj});
                v[ni][nj] = v[ci][cj] + 1;
            }
            
            // ctrl 이동
            for (int d = 0; d < 4; d++) {
                int ni = -1, nj = -1;
                for (int step = 1; step < N; step++) {
                    int pi = ci + di[d] * step, pj = cj + dj[d] * step;
                    
                    if (inRange(pi, pj)) {
                        ni = pi; nj = pj;
                        if (arr[ni][nj] > 0) break;
                    }
                    else break;
                }
                
                if (!inRange(ni, nj)) continue;
                if (v[ni][nj] > 0) continue;
                
                q.add(new int[] {ni, nj});
                v[ni][nj] = v[ci][cj] + 1;
            }
        }
        
        return -1;
        
    }
}