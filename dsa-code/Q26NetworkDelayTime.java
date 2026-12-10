import java.util.*;

public class Q26NetworkDelayTime {
    static int networkDelay(int[][] times, int n, int k) {
        List<List<int[]>> graph = new ArrayList<>();
        for (int i = 0; i <= n; i++) graph.add(new ArrayList<>());
        for (int[] t : times) graph.get(t[0]).add(new int[]{t[1], t[2]});
        int INF = Integer.MAX_VALUE;
        int[] dist = new int[n + 1];
        Arrays.fill(dist, INF);
        dist[k] = 0;
        PriorityQueue<int[]> heap = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        heap.add(new int[]{0, k}); // always expand the closest unfinished node next
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int d = top[0], u = top[1];
            if (d > dist[u]) continue; // stale entry: a shorter path was already found
            for (int[] e : graph.get(u)) {
                if (d + e[1] < dist[e[0]]) {
                    dist[e[0]] = d + e[1];
                    heap.add(new int[]{dist[e[0]], e[0]});
                }
            }
        }
        int best = 0;
        for (int i = 1; i <= n; i++) {
            if (dist[i] == INF) return -1; // someone is never reached
            best = Math.max(best, dist[i]);
        }
        return best; // the slowest node sets the total time
    }

    static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        check(networkDelay(new int[][]{{2, 1, 1}, {2, 3, 1}, {3, 4, 1}}, 4, 2) == 2, "case 1");
        check(networkDelay(new int[][]{{1, 2, 1}}, 2, 2) == -1, "unreachable");
        check(networkDelay(new int[][]{{1, 2, 1}}, 2, 1) == 1, "one edge");
        System.out.println("26 java ok");
    }
}
