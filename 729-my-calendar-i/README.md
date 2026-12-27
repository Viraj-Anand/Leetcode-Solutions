<h2><a href="https://leetcode.com/problems/my-calendar-i">My Calendar I</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Implement a <code>MyCalendar</code> class. <code>book(int startTime, int endTime)</code> adds the half-open event <code>[startTime, endTime)</code> and returns <code>true</code> if it does not cause a <strong>double booking</strong>; otherwise it returns <code>false</code> and does not add the event.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> book(10,20), book(15,25), book(20,30)
<strong>Output:</strong> true, false, true
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= start &lt; end &lt;= 10<sup>9</sup></code></li>
	<li>At most <code>1000</code> calls to <code>book</code>.</li>
</ul>