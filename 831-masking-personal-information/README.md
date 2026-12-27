<h2><a href="https://leetcode.com/problems/masking-personal-information">Masking Personal Information</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>You are given a personal information string <code>s</code>, representing either an <strong>email address</strong> or a <strong>phone number</strong>. Return <em>the <strong>masked</strong> personal information using the below rules</em>.</p>

<p><strong>Email address:</strong> an email is a name, <code>'@'</code>, and a domain. Convert all uppercase letters to lowercase. Replace all letters of the name between the first and last letter with <code>"*****"</code>.</p>

<p><strong>Phone number:</strong> a phone number is formatted as 10 to 13 digits, the last 10 being the local number and the rest the country code, with optional characters <code>'+'</code>, <code>'-'</code>, <code>'('</code>, <code>')'</code>, and <code>' '</code>. Remove those separators. Local number is masked as <code>"***-***-XXXX"</code> where <code>XXXX</code> are the last 4 digits. If there is a country code, prefix it as <code>"+*-"</code>, <code>"+**-"</code> or <code>"+***-"</code> according to its length.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> s = "LeetCode@LeetCode.com"
<strong>Output:</strong> "l*****e@leetcode.com"
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> s = "1(234)567-890"
<strong>Output:</strong> "***-***-7890"
</pre>

<p><strong class="example">Example 3:</strong></p>
<pre>
<strong>Input:</strong> s = "86-(10)12345678"
<strong>Output:</strong> "+**-***-***-5678"
</pre>

<p><strong>Constraints:</strong></p>
<ul>
	<li><code>s</code> is either a valid email or a phone number.</li>
	<li>An email has a name of at least 2 letters; a phone number has 10 to 13 digits.</li>
</ul>