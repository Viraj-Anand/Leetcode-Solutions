<h2><a href="https://leetcode.com/problems/maximum-width-ramp">Maximum Width Ramp</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>A <strong>ramp</strong> in an integer array <code>nums</code> is a pair <code>(i, j)</code> for which <code>i &lt; j</code> and <code>nums[i] &lt;= nums[j]</code>. The <strong>width</strong> of such a ramp is <code>j - i</code>. Given an integer array <code>nums</code>, return <em>the maximum width of a</em> <strong>ramp</strong> <em>in</em> <code>nums</code>. If there is no <strong>ramp</strong> in <code>nums</code>, return <code>0</code>.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [6,0,8,2,1,5]
<strong>Output:</strong> 4
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [9,8,1,0,1,9,4,0,4,1]
<strong>Output:</strong> 7
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul><li><code>2 &lt;= nums.length &lt;= 5 * 10<sup>4</sup></code></li><li><code>0 &lt;= nums[i] &lt;= 5 * 10<sup>4</sup></code></li></ul>
