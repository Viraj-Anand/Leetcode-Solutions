<h2><a href="https://leetcode.com/problems/palindrome-partitioning">Palindrome Partitioning</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given a string <code>s</code>, partition it so every substring is a palindrome and return all possible partitions. Constraints: <code>1 &lt;= s.length &lt;= 16</code>, lowercase letters only.</p>

<p><strong>Approach:</strong> Backtracking over cut positions, with a precomputed DP table <code>pal[i][j]</code> so each palindrome check is O(1). Worst case O(n * 2^n).</p>
