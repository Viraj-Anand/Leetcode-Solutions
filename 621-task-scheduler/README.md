<h2><a href="https://leetcode.com/problems/task-scheduler">Task Scheduler</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>You are given an array of CPU <code>tasks</code>, each labeled with a letter from A to Z, and a number <code>n</code>. Each CPU interval can be idle or allow the completion of one task. Any two tasks with the same label must be separated by at least <code>n</code> intervals. Return the minimum number of CPU intervals required to complete all tasks.</p>

<p><strong class="example">Example 1:</strong></p>
<pre><strong>Input:</strong> tasks = ["A","A","A","B","B","B"], n = 2
<strong>Output:</strong> 8
</pre>
<p><strong class="example">Example 2:</strong></p>
<pre><strong>Input:</strong> tasks = ["A","C","A","B","D","B"], n = 1
<strong>Output:</strong> 6
</pre>
<p><strong>Constraints:</strong></p>
<ul>
	<li><code>1 &lt;= tasks.length &lt;= 10<sup>4</sup></code></li>
	<li><code>tasks[i]</code> is an uppercase English letter.</li>
	<li><code>0 &lt;= n &lt;= 100</code></li>
</ul>
