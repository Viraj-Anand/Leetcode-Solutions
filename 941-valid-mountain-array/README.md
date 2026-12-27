<h2><a href="https://leetcode.com/problems/valid-mountain-array">Valid Mountain Array</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Given an array of integers <code>arr</code>, return <code>true</code> <em>if and only if it is a valid mountain array</em>.</p>

<p><code>arr</code> is a mountain array if <code>arr.length &gt;= 3</code> and there exists some <code>0 &lt; i &lt; arr.length - 1</code> such that <code>arr[0] &lt; arr[1] &lt; ... &lt; arr[i]</code> and <code>arr[i] &gt; arr[i + 1] &gt; ... &gt; arr[arr.length - 1]</code>.</p>

<pre>
<strong>Input:</strong> arr = [2,1]
<strong>Output:</strong> false
</pre>

<pre>
<strong>Input:</strong> arr = [3,5,5]
<strong>Output:</strong> false
</pre>

<pre>
<strong>Input:</strong> arr = [0,3,2,1]
<strong>Output:</strong> true
</pre>
