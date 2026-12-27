<h2><a href="https://leetcode.com/problems/minimum-number-of-refueling-stops">Minimum Number of Refueling Stops</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>A car travels from a starting position to a destination which is <code>target</code> miles east of the starting position. There are gas stations along the way, given as <code>stations[i] = [position<sub>i</sub>, fuel<sub>i</sub>]</code>. The car starts with <code>startFuel</code> liters of fuel and uses one liter per mile. When the car reaches a station, it may stop and transfer all the station's gas into the car.</p>

<p>Return <em>the minimum number of refueling stops the car must make to reach its destination</em>, or <code>-1</code> if it cannot.</p>

<p><strong>Example 1:</strong></p>
<pre>
<strong>Input:</strong> target = 1, startFuel = 1, stations = []
<strong>Output:</strong> 0
</pre>

<p><strong>Example 2:</strong></p>
<pre>
<strong>Input:</strong> target = 100, startFuel = 1, stations = [[10,100]]
<strong>Output:</strong> -1
</pre>

<p><strong>Example 3:</strong></p>
<pre>
<strong>Input:</strong> target = 100, startFuel = 10, stations = [[10,60],[20,30],[30,30],[60,40]]
<strong>Output:</strong> 2
</pre>

<p><strong>Constraints:</strong></p>
<ul><li><code>1 &lt;= target, startFuel &lt;= 10<sup>9</sup></code></li><li><code>0 &lt;= stations.length &lt;= 500</code></li><li><code>stations</code> is sorted by increasing position</li></ul>
