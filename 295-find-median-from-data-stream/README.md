<h2><a href="https://leetcode.com/problems/find-median-from-data-stream">Find Median from Data Stream</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>The median is the middle value in an ordered integer list. If the size of the list is even, the median is the mean of the two middle values.</p>

<p>Implement <code>MedianFinder</code>:</p>
<ul>
	<li><code>MedianFinder()</code> initializes the object.</li>
	<li><code>void addNum(int num)</code> adds the integer <code>num</code> from the data stream to the data structure.</li>
	<li><code>double findMedian()</code> returns the median of all elements so far.</li>
</ul>

<p><strong>Example:</strong> addNum(1), addNum(2), findMedian() &rarr; 1.5, addNum(3), findMedian() &rarr; 2.0</p>
<p><strong>Constraints:</strong> <code>-10<sup>5</sup> &lt;= num &lt;= 10<sup>5</sup></code>; <code>findMedian</code> is only called when there is at least one element.</p>