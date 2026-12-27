<h2><a href="https://leetcode.com/problems/contains-duplicate-iii">Contains Duplicate III</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given an integer array <code>nums</code> and two integers <code>indexDiff</code> and <code>valueDiff</code>. Find a pair of indices <code>(i, j)</code> such that <code>i != j</code>, <code>abs(i - j) &lt;= indexDiff</code> and <code>abs(nums[i] - nums[j]) &lt;= valueDiff</code>. Return <code>true</code> if such a pair exists, otherwise <code>false</code>.</p>

<p><strong class="example">Example 1:</strong> <code>nums = [1,2,3,1], indexDiff = 3, valueDiff = 0</code> &rarr; <code>true</code></p>
<p><strong class="example">Example 2:</strong> <code>nums = [1,5,9,1,5,9], indexDiff = 2, valueDiff = 3</code> &rarr; <code>false</code></p>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>2 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>-10<sup>9</sup> &lt;= nums[i] &lt;= 10<sup>9</sup></code></li>
	<li><code>1 &lt;= indexDiff &lt;= nums.length</code></li>
	<li><code>0 &lt;= valueDiff &lt;= 10<sup>9</sup></code></li>
</ul>
