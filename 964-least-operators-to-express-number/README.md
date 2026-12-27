<h2><a href="https://leetcode.com/problems/least-operators-to-express-number">Least Operators to Express Number</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>Given a single positive integer <code>x</code>, we will write an expression of the form <code>x (op1) x (op2) x (op3) x ...</code> where each operator <code>op1</code>, <code>op2</code>, etc. is either addition, subtraction, multiplication, or division. Division returns rational numbers, there are no parentheses, and multiplication/division happen before addition/subtraction. Unary negation is not allowed.</p>

<p>Return the least number of operators used so that the expression equals <code>target</code>.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> x = 3, target = 19
<strong>Output:</strong> 5
<strong>Explanation:</strong> 3 * 3 + 3 * 3 + 3 / 3.
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> x = 5, target = 501
<strong>Output:</strong> 8
</pre>

<p><strong class="example">Example 3:</strong></p>
<pre>
<strong>Input:</strong> x = 100, target = 100000000
<strong>Output:</strong> 3
</pre>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>2 &lt;= x &lt;= 100</code></li>
	<li><code>1 &lt;= target &lt;= 2 * 10<sup>8</sup></code></li>
</ul>
