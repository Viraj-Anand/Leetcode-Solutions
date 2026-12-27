<h2><a href="https://leetcode.com/problems/frog-jump">Frog Jump</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>A frog starts on the first stone (position 0) and its first jump must be 1 unit. If its last jump was <code>k</code> units, the next is <code>k-1</code>, <code>k</code> or <code>k+1</code>. Given sorted stone positions, return whether it can reach the last stone.</p><pre>
<strong>Input:</strong> stones = [0,1,3,5,6,8,12,17]
<strong>Output:</strong> true
</pre><p>Approach: DP storing the set of jump sizes that reach each stone; O(n^2).</p>
