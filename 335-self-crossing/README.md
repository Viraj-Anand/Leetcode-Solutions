<h2><a href="https://leetcode.com/problems/self-crossing">Self Crossing</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given an array of integers <code>distance</code>. Start at <code>(0, 0)</code> on the X-Y plane and move <code>distance[0]</code> metres north, <code>distance[1]</code> west, <code>distance[2]</code> south, <code>distance[3]</code> east, and so on, turning counter-clockwise after each move.</p>

<p>Return <code>true</code> if your path crosses itself or touches a previous point, and <code>false</code> otherwise.</p>

<pre>
<strong>Input:</strong> distance = [2,1,1,2]
<strong>Output:</strong> true

<strong>Input:</strong> distance = [1,2,3,4]
<strong>Output:</strong> false

<strong>Input:</strong> distance = [1,1,1,2,1]
<strong>Output:</strong> true
</pre>

<h3>Approach</h3>
<p>Case analysis on the newest segment <code>i</code>: it can only hit segment <code>i-3</code> (4th line crosses 1st), <code>i-4</code> (5th line overlaps/touches 1st, requires <code>d[i-1] == d[i-3]</code>), or <code>i-5</code> (6th line crosses 1st). O(n) time, O(1) space.</p>
