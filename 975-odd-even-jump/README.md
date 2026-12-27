<h2><a href="https://leetcode.com/problems/odd-even-jump">Odd Even Jump</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given an integer array <code>arr</code>. From some starting index, you can make a series of jumps. The (1st, 3rd, 5th, ...) jumps are <strong>odd-numbered</strong> and the (2nd, 4th, ...) jumps are <strong>even-numbered</strong>.</p>

<ul>
	<li>During odd-numbered jumps, you jump to the index <code>j &gt; i</code> with the <strong>smallest</strong> <code>arr[j]</code> such that <code>arr[i] &lt;= arr[j]</code>; if several, pick the smallest <code>j</code>.</li>
	<li>During even-numbered jumps, you jump to the index <code>j &gt; i</code> with the <strong>largest</strong> <code>arr[j]</code> such that <code>arr[i] &gt;= arr[j]</code>; if several, pick the smallest <code>j</code>.</li>
</ul>

<p>An index is <strong>good</strong> if starting there you can reach the end of the array (index <code>arr.length - 1</code>) by jumping some number of times (possibly 0). Return <em>the number of <strong>good</strong> starting indices</em>.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> arr = [10,13,12,14,15]
<strong>Output:</strong> 2
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> arr = [2,3,1,1,4]
<strong>Output:</strong> 3
</pre>

<p><strong class="example">Example 3:</strong></p>
<pre>
<strong>Input:</strong> arr = [5,1,3,4,2]
<strong>Output:</strong> 3
</pre>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>1 &lt;= arr.length &lt;= 2 * 10<sup>4</sup></code></li>
	<li><code>0 &lt;= arr[i] &lt; 10<sup>5</sup></code></li>
</ul>
