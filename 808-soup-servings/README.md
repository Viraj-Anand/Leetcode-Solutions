<h2><a href="https://leetcode.com/problems/soup-servings">Soup Servings</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>There are two types of soup: type A and type B. Initially, we have <code>n</code> ml of each type. There are four kinds of operations (each with probability 0.25): serve 100 ml of A and 0 of B; 75 of A and 25 of B; 50 and 50; 25 of A and 75 of B. If the remaining volume is not enough, serve as much as possible. Stop when one type is empty. Return <em>the probability that A becomes empty first, plus half the probability that A and B become empty at the same time</em>. Answers within <code>10<sup>-5</sup></code> are accepted.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> n = 50
<strong>Output:</strong> 0.62500
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 <= n <= 10<sup>9</sup></code></li>
</ul>
