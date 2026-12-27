<h2><a href="https://leetcode.com/problems/largest-divisible-subset">Largest Divisible Subset</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-yellow' alt='Difficulty: Medium' /><hr><p>Given a set of <strong>distinct</strong> positive integers <code>nums</code>, return the largest subset <code>answer</code> such that every pair <code>(answer[i], answer[j])</code> of elements in this subset satisfies <code>answer[i] % answer[j] == 0</code> or <code>answer[j] % answer[i] == 0</code>. If there are multiple solutions, return any of them.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> nums = [1,2,3]
<strong>Output:</strong> [1,2]
<strong>Explanation:</strong> [1,3] is also accepted.
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> nums = [1,2,4,8]
<strong>Output:</strong> [1,2,4,8]
</pre>

<p><strong>Constraints:</strong> <code>1 &lt;= nums.length &lt;= 1000</code>, <code>1 &lt;= nums[i] &lt;= 2 * 10<sup>9</sup></code>, all values unique.</p>
