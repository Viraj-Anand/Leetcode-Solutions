<h2><a href="https://leetcode.com/problems/prison-cells-after-n-days">Prison Cells After N Days</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>There are <code>8</code> prison cells in a row and each cell is either occupied or vacant. Each day, whether the cell is occupied or vacant changes according to the following rules: if a cell has two adjacent neighbors that are both occupied or both vacant, then the cell becomes occupied; otherwise, it becomes vacant. The first and last cells cannot have two adjacent neighbors, so they become vacant. Given the integer array <code>cells</code> (<code>cells[i] == 1</code> if occupied, <code>0</code> if vacant) and an integer <code>n</code>, return the state of the prison after <code>n</code> days.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> cells = [0,1,0,1,1,0,0,1], n = 7
<strong>Output:</strong> [0,0,1,1,0,0,0,0]
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> cells = [1,0,0,1,0,0,1,0], n = 1000000000
<strong>Output:</strong> [0,0,1,1,1,1,1,0]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul><li><code>cells.length == 8</code></li><li><code>cells[i]</code> is either <code>0</code> or <code>1</code></li><li><code>1 &lt;= n &lt;= 10<sup>9</sup></code></li></ul>
