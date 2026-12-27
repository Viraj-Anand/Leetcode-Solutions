<h2><a href="https://leetcode.com/problems/beautiful-array">Beautiful Array</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>An array <code>nums</code> of length <code>n</code> is <strong>beautiful</strong> if it is a permutation of <code>[1, n]</code> and for every <code>i &lt; j</code> there is <strong>no</strong> <code>k</code> with <code>i &lt; k &lt; j</code> such that <code>2 * nums[k] == nums[i] + nums[j]</code>.</p>

<p>Given <code>n</code>, return <em>any beautiful array</em> of length <code>n</code>.</p>

<p><strong>Constraints:</strong> <code>1 &lt;= n &lt;= 1000</code>.</p>

<pre>
<strong>Input:</strong> n = 4
<strong>Output:</strong> [2,1,4,3]
</pre>
