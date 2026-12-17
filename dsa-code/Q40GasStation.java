public class Q40GasStation {
    // total says whether any start works; tank says where the walk must restart
    static int canCompleteCircuit(int[] gas, int[] cost) {
        int total = 0;
        int tank = 0;
        int start = 0;
        for (int i = 0; i < gas.length; i++) {
            int diff = gas[i] - cost[i];
            total += diff;
            tank += diff;
            if (tank < 0) {  // cannot reach station i+1 from this start, so restart after i
                start = i + 1;
                tank = 0;
            }
        }
        return total >= 0 ? start : -1;
    }

    static void check(boolean ok, String name) {
        if (!ok) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        check(canCompleteCircuit(new int[]{1, 2, 3, 4, 5}, new int[]{3, 4, 5, 1, 2}) == 3, "40a");
        check(canCompleteCircuit(new int[]{2, 3, 4}, new int[]{3, 4, 3}) == -1, "40b");
        System.out.println("40 java ok");
    }
}
