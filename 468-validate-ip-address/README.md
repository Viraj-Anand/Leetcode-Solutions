<h2><a href="https://leetcode.com/problems/validate-ip-address">Validate IP Address</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given a string <code>queryIP</code>, return <code>"IPv4"</code> if IP is a valid IPv4 address, <code>"IPv6"</code> if IP is a valid IPv6 address or <code>"Neither"</code> if IP is not a correct IP of any type.</p>

<p>A valid IPv4 address is an IP in the form <code>"x<sub>1</sub>.x<sub>2</sub>.x<sub>3</sub>.x<sub>4</sub>"</code> where <code>0 &lt;= x<sub>i</sub> &lt;= 255</code> and <code>x<sub>i</sub></code> <strong>cannot contain</strong> leading zeros.</p>

<p>A valid IPv6 address is an IP in the form <code>"x<sub>1</sub>:x<sub>2</sub>:x<sub>3</sub>:x<sub>4</sub>:x<sub>5</sub>:x<sub>6</sub>:x<sub>7</sub>:x<sub>8</sub>"</code> where <code>1 &lt;= x<sub>i</sub>.length &lt;= 4</code>, <code>x<sub>i</sub></code> is a hexadecimal string (digits, lowercase or uppercase letters from <code>'a'</code> to <code>'f'</code>). Leading zeros are allowed, and <code>"::"</code> is <strong>not</strong> allowed.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> queryIP = "172.16.254.1"
<strong>Output:</strong> "IPv4"
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> queryIP = "2001:0db8:85a3:0:0:8A2E:0370:7334"
<strong>Output:</strong> "IPv6"
</pre>

<p><strong class="example">Example 3:</strong></p>
<pre>
<strong>Input:</strong> queryIP = "256.256.256.256"
<strong>Output:</strong> "Neither"
</pre>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>queryIP</code> consists only of English letters, digits and the characters <code>'.'</code> and <code>':'</code>.</li>
</ul>