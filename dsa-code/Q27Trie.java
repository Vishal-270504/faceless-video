public class Q27Trie {
    static class Node {
        Node[] kids = new Node[26]; // one slot per lowercase letter
        boolean end;               // true when a word stops here
    }

    static class Trie {
        Node root = new Node();

        void insert(String word) {
            Node node = root;
            for (char ch : word.toCharArray()) {
                int i = ch - 'a';
                if (node.kids[i] == null) node.kids[i] = new Node(); // create the step if missing
                node = node.kids[i];
            }
            node.end = true;
        }

        Node walk(String text) {
            Node node = root;
            for (char ch : text.toCharArray()) {
                node = node.kids[ch - 'a'];
                if (node == null) return null;
            }
            return node;
        }

        boolean search(String word) {
            Node node = walk(word);
            return node != null && node.end;
        }

        boolean startsWith(String prefix) {
            return walk(prefix) != null;
        }
    }

    static void check(boolean ok, String msg) {
        if (!ok) throw new AssertionError(msg);
    }

    public static void main(String[] args) {
        Trie t = new Trie();
        t.insert("apple");
        check(t.search("apple"), "apple");
        check(!t.search("app"), "app is not a word yet");
        check(t.startsWith("app"), "prefix app");
        t.insert("app");
        check(t.search("app"), "app after insert");
        check(!t.startsWith("b"), "no b words");
        System.out.println("27 java ok");
    }
}
