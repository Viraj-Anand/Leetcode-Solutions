<h2><a href="https://leetcode.com/problems/expressive-words">Expressive Words</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Sometimes people repeat letters to represent extra feeling, such as <code>"hello" -> "heeellooo"</code>. A word is <em>stretchy</em> if it can be made equal to <code>s</code> by extending groups of letters so that the group has size three or more. Given a string <code>s</code> and an array of query strings <code>words</code>, return <em>the number of query strings that are stretchy</em>.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = "heeellooo", words = ["hello", "hi", "helo"]
<strong>Output:</strong> 1
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 <= s.length, words.length <= 100</code></li>
	<li><code>1 <= words[i].length <= 100</code></li>
	<li><code>s and words[i] consist of lowercase letters.</code></li>
</ul>
