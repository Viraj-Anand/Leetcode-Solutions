<h2><a href="https://leetcode.com/problems/delete-columns-to-make-sorted-ii">Delete Columns to Make Sorted II</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>You are given an array of <code>n</code> strings <code>strs</code>, all of the same length. We may choose any deletion indices, and we delete all the characters in those indices for each string. Return <em>the minimum possible value of</em> <code>answer.length</code> such that after deletions, the final array has its elements in <strong>lexicographic</strong> order (i.e., <code>strs[0] &lt;= strs[1] &lt;= ... &lt;= strs[n - 1]</code>).</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> strs = ["ca","bb","ac"]
<strong>Output:</strong> 1
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> strs = ["xc","yb","za"]
<strong>Output:</strong> 0
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> strs = ["zyx","wvu","tsr"]
<strong>Output:</strong> 3
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul><li><code>n == strs.length</code></li><li><code>1 &lt;= n &lt;= 100</code></li><li><code>1 &lt;= strs[i].length &lt;= 100</code></li><li><code>strs[i]</code> consists of lowercase English letters</li></ul>
