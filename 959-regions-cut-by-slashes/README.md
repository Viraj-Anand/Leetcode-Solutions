<h2><a href="https://leetcode.com/problems/regions-cut-by-slashes">Regions Cut By Slashes</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>An <code>n x n</code> grid is composed of <code>1 x 1</code> squares where each square consists of a <code>'/'</code>, <code>'\'</code>, or blank space <code>' '</code>. These characters divide the square into contiguous regions. Given the grid <code>grid</code> represented as a string array, return <em>the number of regions</em>.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> grid = [" /","/ "]
<strong>Output:</strong> 2
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> grid = [" /","  "]
<strong>Output:</strong> 1
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> grid = ["/\\","\\/"]
<strong>Output:</strong> 5
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul><li><code>n == grid.length == grid[i].length</code></li><li><code>1 &lt;= n &lt;= 30</code></li><li><code>grid[i][j]</code> is either <code>'/'</code>, <code>'\'</code>, or <code>' '</code></li></ul>
