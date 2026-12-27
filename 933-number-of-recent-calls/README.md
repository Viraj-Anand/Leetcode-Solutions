<h2><a href="https://leetcode.com/problems/number-of-recent-calls">Number of Recent Calls</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Implement the <code>RecentCounter</code> class: <code>RecentCounter()</code> initializes the counter with zero recent requests, and <code>int ping(int t)</code> adds a new request at time <code>t</code> (milliseconds) and returns the number of requests that happened in the inclusive range <code>[t - 3000, t]</code>.</p>

<p>It is guaranteed that every call to <code>ping</code> uses a strictly larger value of <code>t</code> than the previous call.</p>

<pre>
<strong>Input:</strong> ["RecentCounter","ping","ping","ping","ping"] [[],[1],[100],[3001],[3002]]
<strong>Output:</strong> [null,1,2,3,3]
</pre>
