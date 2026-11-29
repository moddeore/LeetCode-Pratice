
class Solution {
    public boolean[] friendRequests(int n, int[][] restrictions, int[][] requests) {

        boolean[] result = new boolean[requests.length];

        int[] parent = new int[n];

        // Initially, everyone belongs to their own group
        for (int i = 0; i < n; i++) {
            parent[i] = i;
        }

        // Process each friend request
        for (int i = 0; i < requests.length; i++) {

            int u = requests[i][0];
            int v = requests[i][1];

            int rootU = find(parent, u);
            int rootV = find(parent, v);

            // Already in the same friend group
            if (rootU == rootV) {
                result[i] = true;
                continue;
            }

            boolean allowed = true;

            // Check all restrictions
            for (int[] restriction : restrictions) {

                int x = find(parent, restriction[0]);
                int y = find(parent, restriction[1]);

                // Joining these groups would violate a restriction
                if ((x == rootU && y == rootV) ||
                    (x == rootV && y == rootU)) {

                    allowed = false;
                    break;
                }
            }

            if (allowed) {
                parent[rootU] = rootV;
                result[i] = true;
            } else {
                result[i] = false;
            }
        }

        return result;
    }

    // Find with path compression
    private int find(int[] parent, int x) {

        if (parent[x] != x) {
            parent[x] = find(parent, parent[x]);
        }

        return parent[x];
    }
}