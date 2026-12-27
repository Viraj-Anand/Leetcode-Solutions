<h2><a href="https://leetcode.com/problems/nth-digit">Nth Digit</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Return the <code>n</code>th digit of the infinite sequence <code>1, 2, 3, ..., 9, 10, 11, ...</code>.</p><pre>
<strong>Input:</strong> n = 11
<strong>Output:</strong> 0
</pre><p>Approach: skip whole blocks of 1-, 2-, 3-digit numbers, then index into the target number; O(log n).</p>
