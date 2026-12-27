<h2><a href="https://leetcode.com/problems/largest-sum-of-averages">Largest Sum of Averages</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>You are given an integer array <code>nums</code> and an integer <code>k</code>. You can partition the array into <strong>at most</strong> <code>k</code> non-empty adjacent subarrays. The <strong>score</strong> of a partition is the sum of the averages of each subarray. Return <em>the largest score you can achieve over all the partitions of</em> <code>nums</code> <em>into at most</em> <code>k</code> <em>subarrays</em>. Answers within <code>10<sup>-6</sup></code> of the actual answer will be accepted.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [9,1,2,3,9], k = 3
<strong>Output:</strong> 20.00000
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 <= nums.length <= 100</code></li>
	<li><code>1 <= nums[i] <= 10<sup>4</sup></code></li>
	<li><code>1 <= k <= nums.length.</code></li>
</ul>
