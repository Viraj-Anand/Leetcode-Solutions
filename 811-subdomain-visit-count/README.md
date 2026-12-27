<h2><a href="https://leetcode.com/problems/subdomain-visit-count">Subdomain Visit Count</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>A website domain <code>"discuss.leetcode.com"</code> consists of various subdomains. Given an array of <strong>count-paired domains</strong> <code>cpdomains</code> (each formatted like <code>"9001 discuss.leetcode.com"</code>), return <em>an array of the count-paired domains of each subdomain in the input</em>. You may return the answer in <strong>any order</strong>.</p>

<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> cpdomains = ["9001 discuss.leetcode.com"]
<strong>Output:</strong> ["9001 leetcode.com","9001 discuss.leetcode.com","9001 com"]
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 <= cpdomains.length <= 100</code></li>
	<li><code>1 <= cpdomains[i].length <= 100</code></li>
	<li><code>count is in [1, 10<sup>4</sup>].</code></li>
</ul>
