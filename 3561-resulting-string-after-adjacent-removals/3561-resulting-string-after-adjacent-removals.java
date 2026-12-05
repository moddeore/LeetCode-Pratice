class Solution {
    public String resultingString(String s) {
        StringBuilder st = new StringBuilder();

        for (char ch : s.toCharArray()) {
            int n = st.length();

            if (n > 0) {
                char last = st.charAt(n - 1);

                if (Math.abs(ch - last) == 1 || Math.abs(ch - last) == 25) {
                    st.deleteCharAt(n - 1);
                    continue;
                }
            }

            st.append(ch);
        }

        return st.toString();
    }
}