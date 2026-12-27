<h2><a href="https://leetcode.com/problems/brick-wall">Brick Wall</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>There is a rectangular brick wall in front of you with <code>n</code> rows of bricks. The <code>i<sup>th</sup></code> row has some number of bricks each of the same height (1 unit) but different widths. The total width of each row is the same.</p>

<p>Draw a vertical line from the top to the bottom and cross the <strong>least</strong> bricks. If your line goes through the edge of a brick, then the brick is not considered as crossed. You cannot draw a line just along one of the two vertical edges of the wall.</p>

<p>Given the 2D array <code>wall</code>, return <em>the minimum number of crossed bricks after drawing such a vertical line</em>.</p>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>n == wall.length</code></li>
	<li><code>1 &lt;= n &lt;= 10<sup>4</sup></code></li>
	<li><code>1 &lt;= wall[i].length &lt;= 10<sup>4</sup></code></li>
	<li><code>1 &lt;= wall[i][j] &lt;= 2<sup>31</sup> - 1</code></li>
</ul>
