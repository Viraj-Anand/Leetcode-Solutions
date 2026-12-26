<h2><a href="https://leetcode.com/problems/minimum-size-subarray-sum">Minimum Size Subarray Sum</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given an array of positive integers <code>nums</code> and a positive integer <code>target</code>, return the minimal length of a subarray whose sum is greater than or equal to <code>target</code>. If there is no such subarray, return <code>0</code>.</p>

<p><strong>Example 1:</strong> <code>target = 7, nums = [2,3,1,2,4,3]</code> &rarr; <code>2</code> (subarray <code>[4,3]</code>)</p>
<p><strong>Example 2:</strong> <code>target = 4, nums = [1,4,4]</code> &rarr; <code>1</code></p>
<p><strong>Example 3:</strong> <code>target = 11, nums = [1,1,1,1,1,1,1,1]</code> &rarr; <code>0</code></p>
<p><strong>Constraints:</strong> <code>1 &lt;= target &lt;= 10<sup>9</sup></code>, <code>1 &lt;= nums.length &lt;= 10<sup>5</sup></code>, <code>1 &lt;= nums[i] &lt;= 10<sup>4</sup></code></p>