<h2><a href="https://leetcode.com/problems/swim-in-rising-water">Swim in Rising Water</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given an <code>n x n</code> integer matrix <code>grid</code> where each value <code>grid[i][j]</code> is the elevation at that point. At time <code>t</code> the water depth everywhere is <code>t</code>. You can swim from a square to a 4-directionally adjacent square if both elevations are at most <code>t</code>. Return <em>the minimum time until you can reach the bottom right square</em> <code>(n - 1, n - 1)</code> starting from <code>(0, 0)</code>.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> grid = [[0,2],[1,3]]
<strong>Output:</strong> 3
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>n == grid.length == grid[i].length</code>, <code>1 &lt;= n &lt;= 50</code>, <code>grid</code> is a permutation of <code>[0, n*n - 1]</code>.</li>
</ul>
