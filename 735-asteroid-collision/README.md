<h2><a href="https://leetcode.com/problems/asteroid-collision">Asteroid Collision</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>We are given an array <code>asteroids</code> of integers. The absolute value is the size and the sign is the direction (positive = right, negative = left). All move at the same speed. When two meet, the smaller explodes; if equal, both explode. Asteroids moving in the same direction never meet. Return the state after all collisions.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> asteroids = [10,2,-5]
<strong>Output:</strong> [10]
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>2 &lt;= asteroids.length &lt;= 10<sup>4</sup></code></li>
	<li><code>-1000 &lt;= asteroids[i] &lt;= 1000</code>, <code>asteroids[i] != 0</code></li>
</ul>