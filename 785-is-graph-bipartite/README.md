<h2><a href="https://leetcode.com/problems/is-graph-bipartite">Is Graph Bipartite?</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>There is an <strong>undirected</strong> graph with <code>n</code> nodes, given as <code>graph</code> where <code>graph[u]</code> is the array of nodes adjacent to <code>u</code>. Return <code>true</code> if and only if it is <strong>bipartite</strong>: the nodes can be split into two sets so that every edge connects a node in one set to a node in the other.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> graph = [[1,2,3],[0,2],[0,1,3],[0,2]]
<strong>Output:</strong> false
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n &lt;= 100</code>, no self-edges or parallel edges, the graph may be disconnected.</li>
</ul>
