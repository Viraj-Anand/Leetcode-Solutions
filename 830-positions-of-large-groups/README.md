<h2><a href="https://leetcode.com/problems/positions-of-large-groups">Positions of Large Groups</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-green' alt='Difficulty: Easy' /><hr><p>In a string <code>s</code> of lowercase letters, these letters form consecutive groups of the same character. A group is <strong>large</strong> if it has 3 or more characters.</p>

<p>Return <em>the intervals <code>[start, end]</code> of every large group sorted in <strong>increasing order by start index</strong></em>.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> s = "abbxxxxzzy"
<strong>Output:</strong> [[3,6]]
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> s = "abc"
<strong>Output:</strong> []
</pre>

<p><strong class="example">Example 3:</strong></p>
<pre>
<strong>Input:</strong> s = "abcdddeeeeaabbbcd"
<strong>Output:</strong> [[3,5],[6,9],[12,14]]
</pre>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>1 &lt;= s.length &lt;= 1000</code></li>
	<li><code>s</code> contains lowercase English letters only.</li>
</ul>