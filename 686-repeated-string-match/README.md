<h2><a href="https://leetcode.com/problems/repeated-string-match">Repeated String Match</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given two strings <code>a</code> and <code>b</code>, return <em>the minimum number of times you should repeat string </em><code>a</code><em> so that string </em><code>b</code><em> is a substring of it</em>. If it is impossible for <code>b</code>&nbsp;to be a substring of <code>a</code> after repeating it, return <code>-1</code>.</p>

<p><strong>Example 1:</strong></p>
<pre>
<strong>Input:</strong> a = "abcd", b = "cdabcdab"
<strong>Output:</strong> 3
</pre>

<p><strong>Example 2:</strong></p>
<pre>
<strong>Input:</strong> a = "a", b = "aa"
<strong>Output:</strong> 2
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= a.length, b.length &lt;= 10<sup>4</sup></code></li>
	<li><code>a</code> and <code>b</code> consist of lowercase English letters.</li>
</ul>
