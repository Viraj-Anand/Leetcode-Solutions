<h2><a href="https://leetcode.com/problems/minesweeper">Minesweeper</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Let's play the minesweeper game! Given an <code>m x n</code> char matrix <code>board</code> (<code>'M'</code> unrevealed mine, <code>'E'</code> unrevealed empty square, <code>'B'</code> revealed blank, digit <code>'1'</code> to <code>'8'</code> revealed square with that many adjacent mines, <code>'X'</code> revealed mine) and a click position <code>click = [click<sub>r</sub>, click<sub>c</sub>]</code> on an unrevealed square (<code>'M'</code> or <code>'E'</code>), return <em>the board after revealing this position according to the Minesweeper rules</em>.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> board = [["E","E","E"],["E","E","M"],["E","E","E"]], click = [0,0]
<strong>Output:</strong> [["B","1","E"],["B","1","M"],["B","1","E"]]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>m == board.length</code></li>
	<li><code>n == board[i].length</code></li>
	<li><code>1 &lt;= m, n &lt;= 50</code></li>
	<li><code>board[i][j]</code> is either <code>'M'</code>, <code>'E'</code>, <code>'B'</code>, or a digit from <code>'1'</code> to <code>'8'</code>.</li>
	<li><code>click.length == 2</code></li>
	<li><code>board[click<sub>r</sub>][click<sub>c</sub>]</code> is either <code>'M'</code> or <code>'E'</code>.</li>
</ul>
