<h2><a href="https://leetcode.com/problems/remove-comments">Remove Comments</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given a C++ program as an array of strings <code>source</code> (one per line), remove <code>//</code> line comments and <code>/* ... */</code> block comments, and return the source code in the same format, omitting lines that become empty.</p>

<p>The first effective comment marker takes precedence; <code>//</code> inside a block comment is ignored, and so is <code>/*</code> inside a line comment. A block comment starts at <code>/*</code> and ends at the next <code>*/</code> (the <code>/*/</code> is not a complete block comment).</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> source = ["a/*comment", "line", "more_comment*/b"]
<strong>Output:</strong> ["ab"]
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= source.length &lt;= 100</code></li>
	<li><code>0 &lt;= source[i].length &lt;= 80</code></li>
</ul>