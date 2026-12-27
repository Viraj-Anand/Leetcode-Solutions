<h2><a href="https://leetcode.com/problems/palindrome-pairs">Palindrome Pairs</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given a <strong>0-indexed</strong> array of <strong>unique</strong> strings <code>words</code>. A <strong>palindrome pair</strong> is a pair of integers <code>(i, j)</code> such that <code>i != j</code> and <code>words[i] + words[j]</code> is a palindrome. Return <em>all palindrome pairs</em>.</p>

<pre>
<strong>Input:</strong> words = ["abcd","dcba","lls","s","sssll"]
<strong>Output:</strong> [[0,1],[1,0],[3,2],[2,4]]

<strong>Input:</strong> words = ["bat","tab","cat"]
<strong>Output:</strong> [[0,1],[1,0]]

<strong>Input:</strong> words = ["a",""]
<strong>Output:</strong> [[0,1],[1,0]]
</pre>

<h3>Approach</h3>
<p>Hash each word's index. For every word and every split <code>prefix | suffix</code>: if the prefix is a palindrome and the reversed suffix is a word, that word goes in front; if the suffix is a palindrome and the reversed prefix is a word, it goes behind. Splitting at both ends covers the empty-string cases, and an <code>empty</code> prefix is only handled once to avoid duplicates. O(n * k^2) time.</p>
