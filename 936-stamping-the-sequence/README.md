<h2><a href="https://leetcode.com/problems/stamping-the-sequence">Stamping The Sequence</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given two strings <code>stamp</code> and <code>target</code>. Initially, there is a string <code>s</code> of length <code>target.length</code> with all <code>s[i] == '?'</code>.</p>

<p>In one turn, you can place <code>stamp</code> over <code>s</code> and replace every letter in <code>s</code> with the corresponding letter from <code>stamp</code>. You want to convert <code>s</code> to <code>target</code> using <strong>at most</strong> <code>10 * target.length</code> turns.</p>

<p>Return <em>an array of the index of the left-most letter being stamped at each turn</em>. If we cannot obtain <code>target</code> from <code>s</code> within <code>10 * target.length</code> turns, return an empty array.</p>

<pre>
<strong>Input:</strong> stamp = "abc", target = "ababc"
<strong>Output:</strong> [0,2]
</pre>
