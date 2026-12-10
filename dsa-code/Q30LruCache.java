import java.util.*;

public class Q30LruCache {
    // the hash part gives O(1) lookup; access order keeps the least recently used key first
    static class LRUCache extends LinkedHashMap<Integer, Integer> {
        private final int capacity;

        LRUCache(int capacity) {
            super(capacity, 0.75f, true); // true = iterate by access order, not insert order
            this.capacity = capacity;
        }

        int get(int key) {
            return super.getOrDefault(key, -1); // a read moves the key to the newest end
        }

        void put(int key, int value) {
            super.put(key, value);
        }

        @Override
        protected boolean removeEldestEntry(Map.Entry<Integer, Integer> eldest) {
            return size() > capacity; // evict the least recently used key when full
        }
    }

    static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        LRUCache c = new LRUCache(2);
        c.put(1, 1);
        c.put(2, 2);
        check(c.get(1) == 1, "get 1");
        c.put(3, 3); // evicts key 2
        check(c.get(2) == -1, "2 evicted");
        c.put(4, 4); // evicts key 1
        check(c.get(1) == -1, "1 evicted");
        check(c.get(3) == 3, "3 kept");
        check(c.get(4) == 4, "4 kept");
        System.out.println("30 java ok");
    }
}
