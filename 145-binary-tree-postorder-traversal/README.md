<h2><a href="https://leetcode.com/problems/binary-tree-postorder-traversal">Binary Tree Postorder Traversal</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Given the root of a binary tree, return the postorder traversal (left, right, node) of its nodes' values. Constraints: nodes in <code>[0, 100]</code>, <code>-100 &lt;= Node.val &lt;= 100</code>.</p>

<p><strong>Approach:</strong> Iterative: a stack visits nodes in (node, right, left) order and the result is reversed. O(n) time.</p>
