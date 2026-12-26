<h2><a href="https://leetcode.com/problems/insert-delete-getrandom-o1">Insert Delete GetRandom O(1)</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Implement the <code>RandomizedSet</code> class:</p>
<ul>
	<li><code>RandomizedSet()</code> initializes the object.</li>
	<li><code>bool insert(int val)</code> inserts <code>val</code> if not present; returns <code>true</code> if it was inserted, <code>false</code> otherwise.</li>
	<li><code>bool remove(int val)</code> removes <code>val</code> if present; returns <code>true</code> if it was removed, <code>false</code> otherwise.</li>
	<li><code>int getRandom()</code> returns a random element from the current set; each element has the same probability.</li>
</ul>

<p>Each function must work in average <code>O(1)</code> time.</p>
<p><strong>Constraints:</strong> <code>-2<sup>31</sup> &lt;= val &lt;= 2<sup>31</sup> - 1</code>; <code>getRandom</code> is only called when the set is non-empty.</p>