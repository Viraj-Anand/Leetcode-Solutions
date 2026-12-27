<h2><a href="https://leetcode.com/problems/random-pick-index">Random Pick Index</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given an integer array <code>nums</code> with possible duplicates, implement <code>pick(target)</code> returning a uniformly random index <code>i</code> with <code>nums[i] == target</code>.</p><pre>
<strong>Input:</strong> [1,2,3,3,3], pick(3)
<strong>Output:</strong> 2, 3 or 4, each with probability 1/3
</pre><p>Approach: reservoir sampling; O(n) per pick, O(1) extra space.</p>
