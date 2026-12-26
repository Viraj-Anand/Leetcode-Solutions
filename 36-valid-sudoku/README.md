<h2><a href="https://leetcode.com/problems/valid-sudoku">Valid Sudoku</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Determine if a <code>9 x 9</code> Sudoku board is valid. Only the <strong>filled cells</strong> need to be validated according to the following rules:</p>

<ol>
	<li>Each row must contain the digits <code>1-9</code> without repetition.</li>
	<li>Each column must contain the digits <code>1-9</code> without repetition.</li>
	<li>Each of the nine <code>3 x 3</code> sub-boxes of the grid must contain the digits <code>1-9</code> without repetition.</li>
</ol>

<p><strong>Note:</strong> A Sudoku board (partially filled) could be valid but is not necessarily solvable. Only the filled cells need to be validated. Empty cells are represented by <code>&#39;.&#39;</code>.</p>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>board.length == 9</code></li>
	<li><code>board[i].length == 9</code></li>
	<li><code>board[i][j]</code> is a digit <code>1-9</code> or <code>&#39;.&#39;</code>.</li>
</ul>
