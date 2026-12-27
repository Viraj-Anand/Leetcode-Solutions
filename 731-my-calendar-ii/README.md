<h2><a href="https://leetcode.com/problems/my-calendar-ii">My Calendar II</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Implement a <code>MyCalendarTwo</code> class. <code>book(int startTime, int endTime)</code> adds the half-open event <code>[startTime, endTime)</code> and returns <code>true</code> if it does not cause a <strong>triple booking</strong>; otherwise it returns <code>false</code> and does not add the event.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> book(10,20), book(50,60), book(10,40), book(5,15), book(5,10), book(25,55)
<strong>Output:</strong> true, true, true, false, true, true
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= start &lt; end &lt;= 10<sup>9</sup></code></li>
	<li>At most <code>1000</code> calls to <code>book</code>.</li>
</ul>