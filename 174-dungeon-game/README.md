<h2><a href="https://leetcode.com/problems/dungeon-game">Dungeon Game</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>The demons had captured the princess and imprisoned her in <strong>the bottom-right corner</strong> of a <code>dungeon</code>. The knight starts in the top-left room and must fight his way to the princess, moving only <strong>rightward</strong> or <strong>downward</strong>. Each room holds an integer: negative values damage the knight, positive values heal him. If his health drops to <code>0</code> or below, he dies.</p>

<p>Return <em>the knight's minimum initial health so that he can rescue the princess</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> dungeon = [[-2,-3,3],[-5,-10,1],[10,30,-5]]
<strong>Output:</strong> 7
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> dungeon = [[0]]
<strong>Output:</strong> 1
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>m == dungeon.length</code>, <code>n == dungeon[i].length</code>, <code>1 &lt;= m, n &lt;= 200</code>, <code>-1000 &lt;= dungeon[i][j] &lt;= 1000</code></li>
</ul>
