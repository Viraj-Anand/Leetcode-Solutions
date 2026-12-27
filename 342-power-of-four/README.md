<h2><a href="https://leetcode.com/problems/power-of-four">Power of Four</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Given an integer <code>n</code>, return <code>true</code> if it is a power of four. Otherwise, return <code>false</code>. An integer <code>n</code> is a power of four if there exists an integer <code>x</code> such that <code>n == 4<sup>x</sup></code>.</p>

<pre>
<strong>Input:</strong> n = 16
<strong>Output:</strong> true

<strong>Input:</strong> n = 5
<strong>Output:</strong> false

<strong>Input:</strong> n = 1
<strong>Output:</strong> true
</pre>

<h3>Approach</h3>
<p>A power of four is a power of two (<code>n &amp; (n-1) == 0</code>) whose single set bit is at an even position (<code>n &amp; 0x55555555 != 0</code>). O(1).</p>
