<h2><a href="https://leetcode.com/problems/pancake-sorting">Pancake Sorting</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given an array of integers <code>arr</code>, sort the array by performing a series of <strong>pancake flips</strong>. In one pancake flip, choose an integer <code>k</code> where <code>1 &lt;= k &lt;= arr.length</code> and reverse the sub-array <code>arr[0...k-1]</code>. Return <em>an array of the</em> <code>k</code><em>-values corresponding to a sequence of pancake flips that sort</em> <code>arr</code>. Any valid answer that sorts the array within <code>10 * arr.length</code> flips will be judged as correct.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> arr = [3,2,4,1]
<strong>Output:</strong> [4,2,4,3]
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> arr = [1,2,3]
<strong>Output:</strong> []
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= arr.length &lt;= 100</code>, <code>1 &lt;= arr[i] &lt;= arr.length</code>, all integers in <code>arr</code> are unique (i.e. <code>arr</code> is a permutation of the integers from <code>1</code> to <code>arr.length</code>).</li>
</ul>
