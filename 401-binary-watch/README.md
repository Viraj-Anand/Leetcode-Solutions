<h2><a href="https://leetcode.com/problems/binary-watch">Binary Watch</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>A binary watch has 4 LEDs for hours (0-11) and 6 for minutes (0-59). Given <code>turnedOn</code>, return all times the watch could show. Minutes have a leading zero; hours do not.</p><pre>
<strong>Input:</strong> turnedOn = 1
<strong>Output:</strong> ["0:01","0:02","0:04","0:08","0:16","0:32","1:00","2:00","4:00","8:00"]
</pre><p>Approach: enumerate all 720 times and count set bits.</p>
