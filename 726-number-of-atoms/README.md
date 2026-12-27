<h2><a href="https://leetcode.com/problems/number-of-atoms">Number of Atoms</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>Given a string <code>formula</code> representing a chemical formula, return <em>the count of each atom</em>.</p>

<p>An atom is an uppercase letter followed by zero or more lowercase letters. A count of 1 is omitted. Parentheses may be followed by a multiplier applying to the whole group.</p>

<p>The result is a string with atoms in sorted order, each followed by its count if greater than 1.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> formula = "K4(ON(SO3)2)2"
<strong>Output:</strong> "K4N2O14S4"
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= formula.length &lt;= 1000</code></li>
	<li>The formula is always valid.</li>
</ul>