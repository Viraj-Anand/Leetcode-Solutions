<h2><a href="https://leetcode.com/problems/reverse-vowels-of-a-string">Reverse Vowels of a String</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Given a string <code>s</code>, reverse only all the vowels in the string and return it. The vowels are <code>'a'</code>, <code>'e'</code>, <code>'i'</code>, <code>'o'</code>, and <code>'u'</code>, in both lower and upper cases, and may appear more than once.</p>

<pre>
<strong>Input:</strong> s = "IceCreAm"
<strong>Output:</strong> "AceCreIm"

<strong>Input:</strong> s = "leetcode"
<strong>Output:</strong> "leotcede"
</pre>

<h3>Approach</h3>
<p>Two pointers from both ends: skip non-vowels, swap vowels, move inward. O(n) time, O(n) for the character list.</p>
