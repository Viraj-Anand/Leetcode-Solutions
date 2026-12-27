<h2><a href="https://leetcode.com/problems/cat-and-mouse">Cat and Mouse</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>A game on an undirected graph is played by two players, Mouse and Cat, who alternate turns. The graph is given as follows: <code>graph[a]</code> is a list of all nodes <code>b</code> such that <code>ab</code> is an edge. The mouse starts at node <code>1</code> and goes first, the cat starts at node <code>2</code> and goes second, and there is a hole at node <code>0</code>. During each player's turn, they must travel along one edge of the graph that meets where they are. The Cat cannot travel to the Hole (node 0).</p>

<p>The game ends when: the cat occupies the same node as the mouse (Cat wins); the mouse reaches the Hole (Mouse wins); or a position is repeated (draw).</p>

<p>Return <code>1</code> if the mouse wins, <code>2</code> if the cat wins, or <code>0</code> if the game is a draw, assuming both players play optimally.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> graph = [[2,5],[3],[0,4,5],[1,4,5],[2,3],[0,2,3]]
<strong>Output:</strong> 0
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> graph = [[1,3],[0],[3],[0,2]]
<strong>Output:</strong> 1
</pre>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>3 &lt;= graph.length &lt;= 50</code></li>
	<li><code>1 &lt;= graph[i].length &lt; graph.length</code></li>
	<li><code>0 &lt;= graph[i][j] &lt; graph.length</code></li>
	<li><code>graph[i][j] != i</code>, <code>graph[i]</code> is unique, and the mouse and the cat can always move.</li>
</ul>
