<h2><a href="https://leetcode.com/problems/delete-columns-to-make-sorted-iii">Delete Columns to Make Sorted III</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given an array of <code>n</code> strings <code>strs</code>, all of the same length. We may choose any deletion indices, and we delete all the characters in those indices for each string. Return <em>the minimum possible value of</em> <code>answer.length</code> such that after deletions, every row of the final array is in <strong>non-decreasing</strong> order.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> strs = ["babca","bbazb"]
<strong>Output:</strong> 3
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> strs = ["edcba"]
<strong>Output:</strong> 4
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> strs = ["ghi","def","abc"]
<strong>Output:</strong> 0
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul><li><code>n == strs.length</code></li><li><code>1 &lt;= n &lt;= 100</code></li><li><code>1 &lt;= strs[i].length &lt;= 100</code></li><li><code>strs[i]</code> consists of lowercase English letters</li></ul>
