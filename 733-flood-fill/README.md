<h2><a href="https://leetcode.com/problems/flood-fill">Flood Fill</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>You are given an <code>m x n</code> integer grid <code>image</code> and integers <code>sr</code>, <code>sc</code> and <code>color</code>. Perform a <strong>flood fill</strong> starting at pixel <code>image[sr][sc]</code>: recolor it and every 4-directionally connected pixel of the same original color to <code>color</code>. Return the modified image.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> image = [[1,1,1],[1,1,0],[1,0,1]], sr = 1, sc = 1, color = 2
<strong>Output:</strong> [[2,2,2],[2,2,0],[2,0,1]]
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= m, n &lt;= 50</code></li>
	<li><code>0 &lt;= image[i][j], color &lt; 2<sup>16</sup></code></li>
</ul>