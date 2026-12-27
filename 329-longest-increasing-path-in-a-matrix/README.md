<h2><a href="https://leetcode.com/problems/longest-increasing-path-in-a-matrix">Longest Increasing Path in a Matrix</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>Given an <code>m x n</code> integers <code>matrix</code>, return <em>the length of the longest increasing path in</em> <code>matrix</code>.</p>

<p>From each cell, you can either move in four directions: left, right, up, or down. You <strong>may not</strong> move <strong>diagonally</strong> or move <strong>outside the boundary</strong>.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> matrix = [[9,9,4],[6,6,8],[2,1,1]]
<strong>Output:</strong> 4
<strong>Explanation:</strong> The longest increasing path is [1, 2, 6, 9].
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> matrix = [[3,4,5],[3,2,6],[2,2,1]]
<strong>Output:</strong> 4
<strong>Explanation:</strong> The longest increasing path is [3, 4, 5, 6].
</pre>

<p><strong class="example">Example 3:</strong></p>
<pre>
<strong>Input:</strong> matrix = [[1]]
<strong>Output:</strong> 1
</pre>

<p><strong>Constraints:</strong></p>
<ul><li><code>m == matrix.length</code></li><li><code>n == matrix[i].length</code></li><li><code>1 &lt;= m, n &lt;= 200</code></li><li><code>0 &lt;= matrix[i][j] &lt;= 2<sup>31</sup> - 1</code></li></ul>
