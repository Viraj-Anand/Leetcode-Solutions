<h2><a href="https://leetcode.com/problems/verify-preorder-serialization-of-a-binary-tree">Verify Preorder Serialization of a Binary Tree</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-yellow' alt='Difficulty: Medium' /><hr><p>One way to serialize a binary tree is to use <strong>preorder traversal</strong>, recording <code>#</code> for a null node. Given a comma-separated string <code>preorder</code>, return <code>true</code> if it is a correct preorder serialization of a binary tree, without reconstructing the tree.</p>

<pre>
<strong>Input:</strong> preorder = "9,3,4,#,#,1,#,#,2,#,6,#,#"
<strong>Output:</strong> true

<strong>Input:</strong> preorder = "1,#"
<strong>Output:</strong> false

<strong>Input:</strong> preorder = "9,#,#,1"
<strong>Output:</strong> false
</pre>

<h3>Approach</h3>
<p>Count open slots. Start with 1 slot; every node consumes one slot, and a non-null node adds two. The slot count must stay positive until the last token and end at exactly 0. O(n) time, O(1) extra space.</p>
