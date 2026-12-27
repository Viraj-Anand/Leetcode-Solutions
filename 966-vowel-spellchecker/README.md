<h2><a href="https://leetcode.com/problems/vowel-spellchecker">Vowel Spellchecker</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given a <code>wordlist</code>, we want to implement a spellchecker that converts a query word into a correct word. For a given <code>query</code> word, the spell checker handles two categories of spelling mistakes: capitalization (matched case-insensitively, returning the first such match in the wordlist) and vowel errors (replacing vowels <code>'a', 'e', 'i', 'o', 'u'</code> with any vowel, after ignoring case, returning the first such match). An exact match takes precedence over capitalization, which takes precedence over vowel errors. If there is no match, return the empty string. Return an array <code>answer</code> where <code>answer[i]</code> is the correct word for <code>query = queries[i]</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> wordlist = ["KiTe","kite","hare","Hare"], queries = ["kite","Kite","KiTe","Hare","HARE","Hear","hear","keti","keet","keto"]
<strong>Output:</strong> ["kite","KiTe","KiTe","Hare","hare","","","KiTe","","KiTe"]
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> wordlist = ["yellow"], queries = ["YellOw"]
<strong>Output:</strong> ["yellow"]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= wordlist.length, queries.length &lt;= 5000</code>, <code>1 &lt;= wordlist[i].length, queries[i].length &lt;= 7</code>, <code>wordlist[i]</code> and <code>queries[i]</code> consist only of English letters.</li>
</ul>
