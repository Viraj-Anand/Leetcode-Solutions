<h2><a href="https://leetcode.com/problems/delete-and-earn">Delete and Earn</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>You are given an integer array <code>nums</code>. In one operation pick any <code>nums[i]</code>, earn <code>nums[i]</code> points, and delete every element equal to <code>nums[i] - 1</code> or <code>nums[i] + 1</code>. Return <em>the maximum points you can earn</em>.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [3,4,2]
<strong>Output:</strong> 6
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 2 * 10<sup>4</sup></code></li>
	<li><code>1 &lt;= nums[i] &lt;= 10<sup>4</sup></code></li>
</ul>