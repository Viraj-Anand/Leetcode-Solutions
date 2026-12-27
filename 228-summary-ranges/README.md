<h2><a href="https://leetcode.com/problems/summary-ranges">Summary Ranges</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>You are given a <strong>sorted unique</strong> integer array <code>nums</code>. Return <em>the <strong>smallest sorted</strong> list of ranges that <strong>cover all the numbers in the array exactly</strong></em>. Each range <code>[a,b]</code> is output as <code>"a-&gt;b"</code> if <code>a != b</code> and <code>"a"</code> if <code>a == b</code>.</p>

<p><strong class="example">Example 1:</strong> <code>nums = [0,1,2,4,5,7]</code> &rarr; <code>["0-&gt;2","4-&gt;5","7"]</code></p>
<p><strong class="example">Example 2:</strong> <code>nums = [0,2,3,4,6,8,9]</code> &rarr; <code>["0","2-&gt;4","6","8-&gt;9"]</code></p>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>0 &lt;= nums.length &lt;= 20</code></li>
	<li><code>-2<sup>31</sup> &lt;= nums[i] &lt;= 2<sup>31</sup> - 1</code></li>
	<li>All the values of <code>nums</code> are <strong>unique</strong> and sorted in ascending order.</li>
</ul>
