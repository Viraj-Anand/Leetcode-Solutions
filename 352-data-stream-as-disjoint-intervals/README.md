<h2><a href="https://leetcode.com/problems/data-stream-as-disjoint-intervals">Data Stream as Disjoint Intervals</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>Given a data stream input of non-negative integers <code>a<sub>1</sub>, a<sub>2</sub>, ..., a<sub>n</sub></code>, summarize the numbers seen so far as a list of disjoint intervals.</p>

<p>Implement the <code>SummaryRanges</code> class:</p>
<ul>
<li><code>SummaryRanges()</code> Initializes the object with an empty stream.</li>
<li><code>void addNum(int value)</code> Adds the integer <code>value</code> to the stream.</li>
<li><code>int[][] getIntervals()</code> Returns a summary of the integers in the stream currently as a list of disjoint intervals <code>[start<sub>i</sub>, end<sub>i</sub>]</code>, sorted by <code>start<sub>i</sub></code>.</li>
</ul>

<p><strong>Constraints:</strong> <code>0 &lt;= value &lt;= 10<sup>4</sup></code>; at most <code>3 * 10<sup>4</sup></code> calls.</p>
