<h2><a href="https://leetcode.com/problems/count-unique-characters-of-all-substrings-of-a-given-string">Count Unique Characters of All Substrings of a Given String</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>Let's define a function <code>countUniqueChars(s)</code> that returns the number of unique characters in <code>s</code> (characters that appear exactly once).</p>

<p>Given a string <code>s</code>, return the sum of <code>countUniqueChars(t)</code> where <code>t</code> is a substring of <code>s</code>. Substrings that repeat are counted every time they appear.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> s = "ABC"
<strong>Output:</strong> 10
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> s = "ABA"
<strong>Output:</strong> 8
</pre>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>1 &lt;= s.length &lt;= 10<sup>5</sup></code></li>
	<li><code>s</code> consists of uppercase English letters only.</li>
</ul>