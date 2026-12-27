<h2><a href="https://leetcode.com/problems/di-string-match">DI String Match</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>A permutation <code>perm</code> of <code>n + 1</code> integers of all the integers in the range <code>[0, n]</code> can be represented as a string <code>s</code> of length <code>n</code> where <code>s[i] == 'I'</code> if <code>perm[i] &lt; perm[i + 1]</code>, and <code>s[i] == 'D'</code> if <code>perm[i] &gt; perm[i + 1]</code>.</p>

<p>Given a string <code>s</code>, reconstruct the permutation as an integer array of length <code>n + 1</code>. If there are multiple valid permutations, return <strong>any of them</strong>.</p>

<pre>
<strong>Input:</strong> s = "IDID"
<strong>Output:</strong> [0,4,1,3,2]
</pre>

<pre>
<strong>Input:</strong> s = "III"
<strong>Output:</strong> [0,1,2,3]
</pre>

<pre>
<strong>Input:</strong> s = "DDI"
<strong>Output:</strong> [3,2,0,1]
</pre>
