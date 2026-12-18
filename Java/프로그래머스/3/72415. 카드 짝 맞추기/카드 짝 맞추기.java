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
    
    void dfs(int[][] arr, int r, int c, boolean foundOne, int curDist) {
        if (curDist >= answer) return;

        int card = arr[r][c];
        arr[r][c] = 0;                 // 떠날 칸을 먼저 지움
        boolean done = true;

        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                if (arr[i][j] == 0) continue;
                done = false;          // 남은 카드가 있음
                if (foundOne && arr[i][j] != card) continue;
                dfs(arr, i, j, !foundOne, curDist + bfs(arr, r, c, i, j) + 1);
            }
        }

        if (done) answer = curDist;
        arr[r][c] = card;              // 되돌리기
    }
    
    public int solution(int[][] board, int r, int c) {
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                if (board[i][j] == 0) continue;
                dfs(board, i, j, true, bfs(board, r, c, i, j) + 1);
            }
        }
        return answer;
    }

    void visit(Queue<int[]> q, int[][] v, int i, int j, int dist) {
        if (!inRange(i, j) || v[i][j] > 0) return;
        v[i][j] = dist;
        q.add(new int[] {i, j});
    }

    int bfs(int[][] arr, int si, int sj, int ei, int ej) {
        Queue<int[]> q = new ArrayDeque<>();
        int[][] v = new int[N][N];
        visit(q, v, si, sj, 1);

        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int ci = cur[0], cj = cur[1];
            int next = v[ci][cj] + 1;
            if (ci == ei && cj == ej) return v[ci][cj] - 1;

            for (int d = 0; d < 4; d++) {
                visit(q, v, ci + di[d], cj + dj[d], next);       // 한 칸 이동

                int ni = ci, nj = cj;                            // Ctrl 이동
                while (inRange(ni + di[d], nj + dj[d])) {
                    ni += di[d];
                    nj += dj[d];
                    if (arr[ni][nj] > 0) break;
                }
                visit(q, v, ni, nj, next);
            }
        }
        return -1;
    }
}