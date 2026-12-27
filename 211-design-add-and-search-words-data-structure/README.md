<h2><a href="https://leetcode.com/problems/design-add-and-search-words-data-structure">Design Add and Search Words Data Structure</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Design a data structure that supports adding new words and finding if a string matches any previously added string.</p>

<p>Implement <code>WordDictionary</code>: <code>addWord(word)</code> adds <code>word</code>; <code>search(word)</code> returns <code>true</code> if there is any string that matches <code>word</code>. <code>word</code> may contain dots <code>'.'</code> where a dot can match any letter.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong>
["WordDictionary","addWord","addWord","addWord","search","search","search","search"]
[[],["bad"],["dad"],["mad"],["pad"],["bad"],[".ad"],["b.."]]
<strong>Output:</strong>
[null,null,null,null,false,true,true,true]
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= word.length &lt;= 25</code></li>
	<li>At most <code>2</code> dots in <code>word</code> for <code>search</code> queries.</li>
</ul>