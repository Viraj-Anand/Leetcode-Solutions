<h2><a href="https://leetcode.com/problems/valid-perfect-square">Valid Perfect Square</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Given a positive integer <code>num</code>, return <code>true</code> if <code>num</code> is a perfect square or <code>false</code> otherwise. You must not use any built-in library function, such as <code>sqrt</code>.</p>

<pre>
<strong>Input:</strong> num = 16
<strong>Output:</strong> true

<strong>Input:</strong> num = 14
<strong>Output:</strong> false
</pre>

<h3>Approach</h3>
<p>Binary search the root in <code>[1, num]</code> and compare <code>mid * mid</code> with <code>num</code>. O(log n) time, O(1) space.</p>
