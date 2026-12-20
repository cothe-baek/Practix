import java.util.*;

class Solution {
    int[][] apps = new int[101][];
    int[] di = new int[] {0, 0, 1, 0, -1};
    int[] dj = new int[] {0, 1, 0, -1, 0};
    
    public void init(int[][] arr) {
        int N = arr.length, M = arr[0].length;
        // 준비: 앱마다 (행, 열, 크기) 저장
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < M; j++) {
                if (arr[i][j] == 0) continue;
                int id = arr[i][j];
                
                if (apps[id] == null) {
                    apps[id] = new int[] {i, j, 1};
                } else {
                    int si = apps[id][0];
                    apps[id][2] = i - si + 1;
                }
            }
        }
    }
    
    public boolean overlap(int cur, int other) {
        int curR = apps[cur][0], curC = apps[cur][1], curS = apps[cur][2];
        int otherR = apps[other][0], otherC = apps[other][1], otherS = apps[other][2];
        boolean row = false, col = false;
        
        if ((curR <= otherR && otherR <= curR + curS - 1) || (otherR <= curR && curR <= otherR + otherS - 1)) row = true;
        if ((curC <= otherC && otherC <= curC + curS - 1) || (otherC <= curC && curC <= otherC + otherS - 1)) col = true;
        return row && col;
    }
    
    public int[][] solution(int[][] arr, int[][] commands) {
        int[][] answer = {};
        int N = arr.length, M = arr[0].length;
        
        init(arr);
        
        for (int[] q : commands) {
            // 1. 밀어야 할 앱을 전부 한 칸씩 옮긴다 (좌표만 변경)
            //    - 밖으로 나가면 반대편으로 보내고 "넘어온 앱"으로 표시
            int id = q[0], d = q[1];
            
            Map<Integer, Set<Integer>> pushedBy = new HashMap<>();
            pushedBy.put(id, new HashSet<>());
            
            while (!pushedBy.isEmpty()) {
                Map<Integer, Set<Integer>> newPushedBy = new HashMap<>();
                Set<Integer> wrapped = new HashSet<>();
                
                for (int cur : pushedBy.keySet()) {
                    apps[cur][0] += di[d];
                    apps[cur][1] += dj[d];
                    int r = apps[cur][0], c = apps[cur][1], s = apps[cur][2];
                    
                    // 넘어가는 경우
                    if (r < 0) {
                        apps[cur][0] = N - s;
                        wrapped.add(cur);
                    } else if (r + s - 1 >= N) {
                        apps[cur][0] = 0;
                        wrapped.add(cur);
                    } else if (c < 0) {
                        apps[cur][1] = M - s;
                        wrapped.add(cur);
                    } else if (c + s - 1 >= M) {
                        apps[cur][1] = 0;
                        wrapped.add(cur);
                    }
                }
                    
                for (int cur : pushedBy.keySet()) {
                    for (int other = 1; other <= 100; other++) {
                        if (apps[other] == null || other == cur) continue;
                        if (!overlap(cur, other)) continue;

                        int pusher = cur, pushed = other;
                        if (pushedBy.get(cur).contains(other)) {
                            pusher = other;
                            pushed = cur;
                        }
                        if (wrapped.contains(pushed) && !wrapped.contains(pusher)) {
                            int tmp = pushed;
                            pushed = pusher;
                            pusher = tmp;
                        }

                        newPushedBy.computeIfAbsent(pushed, k -> new HashSet<>()).add(pusher);
                    }
                }
                
                pushedBy = newPushedBy;
            }
        }
        
        answer = new int[N][M];
        
        for (int id = 1; id <= 100; id++) {
            if (apps[id] == null) continue;
            int r = apps[id][0], c = apps[id][1], s = apps[id][2];
            
            for (int i = r; i < r + s; i++) {
                for (int j = c; j < c + s; j++) {
                    answer[i][j] = id;
                }
            }
        }
        
        return answer;
    }
}