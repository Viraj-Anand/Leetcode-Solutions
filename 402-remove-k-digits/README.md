<h2><a href="https://leetcode.com/problems/remove-k-digits">Remove K Digits</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given a numeric string <code>num</code> and integer <code>k</code>, remove <code>k</code> digits so the resulting number is the smallest possible, with no leading zeros (<code>"0"</code> if empty).</p><pre>
<strong>Input:</strong> num = "1432219", k = 3
<strong>Output:</strong> "1219"
</pre><p>Approach: monotonic increasing stack; O(n).</p>
