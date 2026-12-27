<h2><a href="https://leetcode.com/problems/array-nesting">Array Nesting</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>You are given an integer array <code>nums</code> of length <code>n</code> where <code>nums</code> is a permutation of the numbers in the range <code>[0, n - 1]</code>.</p>

<p>You should build a set <code>s[k] = {nums[k], nums[nums[k]], nums[nums[nums[k]]], ... }</code> subjected to the following rule: the first element in <code>s[k]</code> starts with the selection of the element <code>nums[k]</code> of <code>index = k</code>, and the next element in <code>s[k]</code> should be <code>nums[nums[k]]</code>, and so on, stopping just before a duplicate element occurs in <code>s[k]</code>.</p>

<p>Return <em>the longest length of a set</em> <code>s[k]</code>.</p>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>0 &lt;= nums[i] &lt; nums.length</code></li>
	<li>All the values of <code>nums</code> are <strong>unique</strong>.</li>
</ul>
