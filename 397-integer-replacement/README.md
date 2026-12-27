<h2><a href="https://leetcode.com/problems/integer-replacement">Integer Replacement</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given a positive integer <code>n</code>: if even replace with <code>n/2</code>, otherwise with <code>n+1</code> or <code>n-1</code>. Return the minimum operations to reach <code>1</code>.</p><pre>
<strong>Input:</strong> n = 7
<strong>Output:</strong> 4
</pre><p>Approach: greedy on the low bits (prefer <code>n+1</code> when <code>n%4==3</code>, except <code>n==3</code>); O(log n).</p>
