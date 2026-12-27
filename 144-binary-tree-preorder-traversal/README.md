<h2><a href="https://leetcode.com/problems/binary-tree-preorder-traversal">Binary Tree Preorder Traversal</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Given the root of a binary tree, return the preorder traversal (node, left, right) of its nodes' values. Constraints: nodes in <code>[0, 100]</code>, <code>-100 &lt;= Node.val &lt;= 100</code>.</p>

<p><strong>Approach:</strong> Iterative with an explicit stack: pop a node, record it, push right then left so left is processed first. O(n) time.</p>
