<h2><a href="https://leetcode.com/problems/rotate-function">Rotate Function</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>For <code>nums</code> of length <code>n</code>, let <code>F(k) = 0*arrk[0] + 1*arrk[1] + ... + (n-1)*arrk[n-1]</code> where <code>arrk</code> is <code>nums</code> rotated clockwise by <code>k</code>. Return the maximum of <code>F(0..n-1)</code>.</p><pre>
<strong>Input:</strong> nums = [4,3,2,6]
<strong>Output:</strong> 26
</pre><p>Approach: <code>F(k) = F(k-1) + sum - n*nums[n-k]</code>; O(n).</p>
