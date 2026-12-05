public class Q20KokoBananas {
    static int minEatingSpeed(int[] piles, int h) {
        int lo = 1, hi = 0;
        for (int p : piles) hi = Math.max(hi, p); // the answer is a speed between 1 and the biggest pile
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long hours = 0;
            for (int p : piles) hours += (p + mid - 1) / mid; // round up per pile
            if (hours <= h) hi = mid;      // this speed works, try slower
            else lo = mid + 1;             // too slow, go faster
        }
        return lo;
    }

    public static void main(String[] a) {
        assert minEatingSpeed(new int[]{3, 6, 7, 11}, 8) == 4;
        assert minEatingSpeed(new int[]{30, 11, 23, 4, 20}, 5) == 30;
        assert minEatingSpeed(new int[]{30, 11, 23, 4, 20}, 6) == 23;
        System.out.println("20 java ok");
    }
}
