<h2><a href="https://leetcode.com/problems/k-th-symbol-in-grammar">K-th Symbol in Grammar</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>We build a table of <code>n</code> rows (1-indexed). We start by writing <code>0</code> in the 1st row. Now in every subsequent row, we look at the previous row and replace each occurrence of <code>0</code> with <code>01</code>, and each occurrence of <code>1</code> with <code>10</code>. Given integers <code>n</code> and <code>k</code>, return the <code>k<sup>th</sup></code> (1-indexed) symbol in the <code>n<sup>th</sup></code> row.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> n = 2, k = 1
<strong>Output:</strong> 0
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n &lt;= 30</code>, <code>1 &lt;= k &lt;= 2<sup>n - 1</sup></code>.</li>
</ul>
