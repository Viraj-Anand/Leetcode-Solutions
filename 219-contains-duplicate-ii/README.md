<h2><a href="https://leetcode.com/problems/contains-duplicate-ii">Contains Duplicate II</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Given an integer array <code>nums</code> and an integer <code>k</code>, return <code>true</code> if there are two <strong>distinct indices</strong> <code>i</code> and <code>j</code> in the array such that <code>nums[i] == nums[j]</code> and <code>abs(i - j) &lt;= k</code>.</p>

<p><strong class="example">Example 1:</strong> <code>nums = [1,2,3,1], k = 3</code> &rarr; <code>true</code></p>
<p><strong class="example">Example 2:</strong> <code>nums = [1,0,1,1], k = 1</code> &rarr; <code>true</code></p>
<p><strong class="example">Example 3:</strong> <code>nums = [1,2,3,1,2,3], k = 2</code> &rarr; <code>false</code></p>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>-10<sup>9</sup> &lt;= nums[i] &lt;= 10<sup>9</sup></code></li>
	<li><code>0 &lt;= k &lt;= 10<sup>5</sup></code></li>
</ul>
