<h2><a href="https://leetcode.com/problems/number-of-lines-to-write-string">Number of Lines To Write String</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>You are given a string <code>s</code> of lowercase English letters and an array <code>widths</code> denoting how many pixels wide each lowercase letter is. Write <code>s</code> across several lines, where each line is no longer than <code>100</code> pixels. Return an array <code>result</code> of length 2 where <code>result[0]</code> is the total number of lines and <code>result[1]</code> is the width of the last line in pixels.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> widths = [4,10,10,...,10], s = "bbbcccdddaaa"
<strong>Output:</strong> [2,4]
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 <= s.length <= 1000</code></li>
	<li><code>widths.length == 26</code></li>
	<li><code>2 <= widths[i] <= 10.</code></li>
</ul>
