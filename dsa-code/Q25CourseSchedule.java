import java.util.*;

public class Q25CourseSchedule {
    static boolean canFinish(int numCourses, int[][] prereqs) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) graph.add(new ArrayList<>());
        int[] indeg = new int[numCourses]; // how many prerequisites are still unfinished
        for (int[] p : prereqs) {
            graph.get(p[1]).add(p[0]);
            indeg[p[0]]++;
        }
        Deque<Integer> ready = new ArrayDeque<>();
        for (int c = 0; c < numCourses; c++) if (indeg[c] == 0) ready.add(c);
        int done = 0;
        while (!ready.isEmpty()) {
            int c = ready.poll();
            done++;
            for (int nxt : graph.get(c)) {
                if (--indeg[nxt] == 0) ready.add(nxt); // all its prerequisites are finished now
            }
        }
        return done == numCourses; // a cycle leaves some courses stuck with indegree > 0
    }

    static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        check(canFinish(2, new int[][]{{1, 0}}), "case 1");
        check(!canFinish(2, new int[][]{{1, 0}, {0, 1}}), "cycle");
        check(canFinish(4, new int[][]{{1, 0}, {2, 1}, {3, 2}}), "chain");
        check(canFinish(3, new int[][]{}), "no prereqs");
        System.out.println("25 java ok");
    }
}
