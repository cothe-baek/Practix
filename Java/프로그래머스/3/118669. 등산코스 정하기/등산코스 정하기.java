import java.util.*;

class Solution {
    static class Edge {
        int to, w;
        Edge(int to, int w) {
            this.to = to;
            this.w = w;
        }
    }
    
    public int[] solution(int N, int[][] paths, int[] gates, int[] summits) {
        int[] answer = {};
        List<List<Edge>> graph = new ArrayList<>();
        for (int i = 0; i < N+1; i++) graph.add(new ArrayList<>());
        PriorityQueue<int[]> hq = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        int[] dist = new int[N+1];
        Arrays.fill(dist, Integer.MAX_VALUE);
        for (int i : gates) dist[i] = 0;
        dist[0] = 0;
        Set<Integer> summitSet = new HashSet<>();
        for (int i : summits) summitSet.add(i);
        
        for (int[] path : paths) {
            int i = path[0], j = path[1], k = path[2];
            graph.get(i).add(new Edge(j, k));
            graph.get(j).add(new Edge(i, k));
        }
        
        // Dijkstra
        for (int gate : gates) {
            hq.add(new int[] {0, gate});
        }
        
        while (!hq.isEmpty()) {
            int[] c = hq.poll();
            
            if (c[0] > dist[c[1]]) continue;
            
            for (Edge e : graph.get(c[1])) {
                int ndist = Math.max(c[0], e.w);
                
                if (ndist < dist[e.to]) {
                    dist[e.to] = ndist;
                    if (summitSet.contains(e.to)) continue;
                    hq.add(new int[] {ndist, e.to});
                }
            }
        }
        
        List<int[]> lst = new ArrayList<>();
        
        for (int i : summits) {
            lst.add(new int[] {i, dist[i]});
        }
        
        lst.sort((a, b) -> {
            if (a[1] == b[1]) {
                return Integer.compare(a[0], b[0]);
            }
            return Integer.compare(a[1], b[1]);
        });
        
        System.out.println(Arrays.deepToString(lst.toArray()));
        
        return lst.get(0);
    }
}