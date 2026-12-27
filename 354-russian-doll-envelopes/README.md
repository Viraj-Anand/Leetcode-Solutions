<h2><a href="https://leetcode.com/problems/russian-doll-envelopes">Russian Doll Envelopes</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given a 2D array of integers <code>envelopes</code> where <code>envelopes[i] = [w<sub>i</sub>, h<sub>i</sub>]</code> represents the width and the height of an envelope. One envelope can fit into another if and only if both the width and height of one envelope are <strong>strictly greater</strong> than the other envelope's width and height.</p>

<p>Return <em>the maximum number of envelopes you can Russian doll (put one inside the other)</em>. You cannot rotate an envelope.</p>

<pre>
<strong>Input:</strong> envelopes = [[5,4],[6,4],[6,7],[2,3]]
<strong>Output:</strong> 3

<strong>Input:</strong> envelopes = [[1,1],[1,1],[1,1]]
<strong>Output:</strong> 1
</pre>

<h3>Approach</h3>
<p>Sort by width ascending and, for equal widths, height <strong>descending</strong>, so two envelopes of the same width can never both be in a strictly increasing height subsequence. Then the answer is the strict LIS of the heights, computed with binary search in O(n log n).</p>
