<h2><a href="https://leetcode.com/problems/basic-calculator">Basic Calculator</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>Given a string <code>s</code> representing a valid expression, implement a basic calculator to evaluate it, and return <em>the result of the evaluation</em>. You are not allowed to use <code>eval()</code>.</p>

<p>The expression contains digits, <code>+</code>, <code>-</code>, <code>(</code>, <code>)</code> and spaces. <code>-</code> may be used as a unary operation (e.g. <code>"-(2 + 3)"</code>, <code>"-2"</code>), but <code>+</code> may not.</p>

<p><strong class="example">Example 1:</strong> <code>s = "1 + 1"</code> &rarr; <code>2</code></p>
<p><strong class="example">Example 2:</strong> <code>s = " 2-1 + 2 "</code> &rarr; <code>3</code></p>
<p><strong class="example">Example 3:</strong> <code>s = "(1+(4+5+2)-3)+(6+8)"</code> &rarr; <code>23</code></p>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>1 &lt;= s.length &lt;= 3 * 10<sup>5</sup></code></li>
	<li><code>s</code> consists of digits, <code>+</code>, <code>-</code>, <code>(</code>, <code>)</code> and <code> </code>.</li>
	<li><code>s</code> represents a valid expression.</li>
</ul>
