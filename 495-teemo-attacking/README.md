<h2><a href="https://leetcode.com/problems/teemo-attacking">Teemo Attacking</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Teemo attacks Ashe at the given times <code>timeSeries</code> (non-decreasing); each attack poisons Ashe for exactly <code>duration</code> seconds. An attack during poison resets the timer (it does not stack). Return the total number of seconds Ashe is poisoned.</p>
<p><strong class="example">Example 1:</strong></p>
<pre><strong>Input:</strong> timeSeries = [1,4], duration = 2
<strong>Output:</strong> 4</pre>
<p><strong class="example">Example 2:</strong></p>
<pre><strong>Input:</strong> timeSeries = [1,2], duration = 2
<strong>Output:</strong> 3</pre>
<p><strong>Constraints:</strong></p>
<ul><li><code>1 &lt;= timeSeries.length &lt;= 10<sup>4</sup></code></li>
<li><code>0 &lt;= timeSeries[i], duration &lt;= 10<sup>7</sup></code></li></ul>
