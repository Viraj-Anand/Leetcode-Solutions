<h2><a href="https://leetcode.com/problems/max-increase-to-keep-city-skyline">Max Increase to Keep City Skyline</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>There is a city composed of <code>n x n</code> blocks, where each block contains a single building shaped like a vertical square prism. You are given an <code>n x n</code> integer matrix <code>grid</code> where <code>grid[r][c]</code> is the height of the building in row <code>r</code> and column <code>c</code>. The skyline viewed from each cardinal direction must not change. Return <em>the maximum total sum that the height of the buildings can be increased by without changing the skyline</em>.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> grid = [[3,0,8,4],[2,4,5,7],[9,2,6,3],[0,3,1,0]]
<strong>Output:</strong> 35
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>n == grid.length == grid[r].length</code></li>
	<li><code>2 <= n <= 50</code></li>
	<li><code>0 <= grid[r][c] <= 100.</code></li>
</ul>
