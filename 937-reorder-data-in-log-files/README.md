<h2><a href="https://leetcode.com/problems/reorder-data-in-log-files">Reorder Data in Log Files</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>You are given an array of <code>logs</code>. Each log is a space-delimited string of words, where the first word is the <strong>identifier</strong>. Every log after the identifier is either all lowercase-letter words (<strong>letter-log</strong>) or all digit words (<strong>digit-log</strong>).</p>

<p>Reorder so that all letter-logs come before digit-logs, letter-logs are sorted lexicographically by contents (ties broken by identifier), and digit-logs keep their relative order. Return the final order of the logs.</p>

<pre>
<strong>Input:</strong> logs = ["dig1 8 1 5 1","let1 art can","dig2 3 6","let2 own kit dig","let3 art zero"]
<strong>Output:</strong> ["let1 art can","let3 art zero","let2 own kit dig","dig1 8 1 5 1","dig2 3 6"]
</pre>
