<h2><a href="https://leetcode.com/problems/compare-version-numbers">Compare Version Numbers</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Compare two version strings made of dot-separated revisions. Compare revisions as integers (leading zeros ignored, missing revisions are 0). Return <code>-1</code> if <code>version1 &lt; version2</code>, <code>1</code> if greater, otherwise <code>0</code>.</p>

<p><strong>Approach:</strong> Split on dots, pad the shorter list with <code>"0"</code> and compare integer revisions left to right.</p>
