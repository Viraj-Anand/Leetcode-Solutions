<h2><a href="https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array">Maximum XOR of Two Numbers in an Array</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given an integer array <code>nums</code>, return the maximum result of <code>nums[i] XOR nums[j]</code>, where <code>0 &lt;= i &lt;= j &lt; n</code>.</p>

<p><strong>Approach:</strong> Build the answer bit by bit from the top: for each prefix length, check via a set of prefixes whether the candidate (answer | bit) is the XOR of two prefixes. O(32n).</p>
