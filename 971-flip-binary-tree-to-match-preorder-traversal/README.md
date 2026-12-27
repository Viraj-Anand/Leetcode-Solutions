<h2><a href="https://leetcode.com/problems/flip-binary-tree-to-match-preorder-traversal">Flip Binary Tree To Match Preorder Traversal</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>You are given the <code>root</code> of a binary tree with <code>n</code> nodes, where each node is uniquely assigned a value from <code>1</code> to <code>n</code>. You are also given a sequence of <code>n</code> values <code>voyage</code>, which is the <strong>desired</strong> pre-order traversal of the binary tree. Any node in the binary tree can be <strong>flipped</strong> by swapping its left and right subtrees. Flip the <strong>smallest</strong> number of nodes so that the pre-order traversal of the tree <strong>matches</strong> <code>voyage</code>. Return <em>a list of the values of all <strong>flipped</strong> nodes. You may return the answer in <strong>any order</strong>. If it is <strong>impossible</strong> to flip the nodes in the tree to make the pre-order traversal match</em> <code>voyage</code><em>, return the list</em> <code>[-1]</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> root = [1,2], voyage = [2,1]
<strong>Output:</strong> [-1]
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> root = [1,2,3], voyage = [1,3,2]
<strong>Output:</strong> [1]
</pre>

<p><strong class="example">Example 3:</strong></p>
<pre>
<strong>Input:</strong> root = [1,2,3], voyage = [1,2,3]
<strong>Output:</strong> []
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>n == number of nodes in the tree</code>, <code>n == voyage.length</code>, <code>1 &lt;= n &lt;= 100</code>, <code>1 &lt;= Node.val, voyage[i] &lt;= n</code>, all the values in the tree are <strong>unique</strong>, all the values in <code>voyage</code> are <strong>unique</strong>.</li>
</ul>
