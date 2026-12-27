<h2><a href="https://leetcode.com/problems/word-break-ii">Word Break II</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>Given a string <code>s</code> and a dictionary <code>wordDict</code>, add spaces to <code>s</code> to build every sentence in which each word is in the dictionary. Words may be reused; answers may be returned in any order.</p>

<p><strong>Approach:</strong> Memoised DFS over start index, trying only substrings up to the longest dictionary word; each index's sentence list is computed once.</p>
