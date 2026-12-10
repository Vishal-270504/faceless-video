public class Q24NumberOfProvinces {
    static int[] parent;

    static int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]]; // path halving keeps trees short
            x = parent[x];
        }
        return x;
    }

    static int findCircles(int[][] isConnected) {
        int n = isConnected.length;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i; // each city starts as its own group
        int groups = n;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (isConnected[i][j] == 1) {
                    int ri = find(i), rj = find(j);
                    if (ri != rj) { // two groups merge into one
                        parent[ri] = rj;
                        groups--;
                    }
                }
            }
        }
        return groups;
    }

    static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        check(findCircles(new int[][]{{1, 1, 0}, {1, 1, 0}, {0, 0, 1}}) == 2, "case 1");
        check(findCircles(new int[][]{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}) == 3, "case 2");
        check(findCircles(new int[][]{{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}) == 1, "case 3");
        System.out.println("24 java ok");
    }
}
