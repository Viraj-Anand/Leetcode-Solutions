<h2><a href="https://leetcode.com/problems/patching-array">Patching Array</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>Given a sorted integer array <code>nums</code> and an integer <code>n</code>, add/patch elements to the array such that any number in the range <code>[1, n]</code> inclusive can be formed by the sum of some elements in the array.</p>

<p>Return <em>the minimum number of patches required</em>.</p>

<pre>
<strong>Input:</strong> nums = [1,3], n = 6
<strong>Output:</strong> 1

<strong>Input:</strong> nums = [1,5,10], n = 20
<strong>Output:</strong> 2

<strong>Input:</strong> nums = [1,2,2], n = 5
<strong>Output:</strong> 0
</pre>

<h3>Approach</h3>
<p>Greedy. Keep <code>reach</code>, the largest value such that every number in <code>[1, reach)</code> is formable. If the next element is <code>&lt;= reach</code> it extends the range; otherwise patch <code>reach</code> itself, which doubles the range. O(m + log n) time, O(1) space.</p>
