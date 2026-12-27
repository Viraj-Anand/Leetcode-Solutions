<h2><a href="https://leetcode.com/problems/simplify-path">Simplify Path</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>You are given an <em>absolute</em> path for a Unix-style file system, which always begins with a slash <code>&#39;/&#39;</code>. Your task is to transform this absolute path into its <strong>simplified canonical path</strong>.</p>

<p>In a Unix-style file system, a period <code>&#39;.&#39;</code> refers to the current directory, a double period <code>&#39;..&#39;</code> refers to the directory up a level, and any multiple consecutive slashes (i.e. <code>&#39;//&#39;</code>) are treated as a single slash <code>&#39;/&#39;</code>. For this problem, any other format of periods such as <code>&#39;...&#39;</code> are treated as file/directory names.</p>

<p>The <strong>canonical path</strong> should have the following format:</p>

<ul>
	<li>The path starts with a single slash <code>&#39;/&#39;</code>.</li>
	<li>Any two directories are separated by a single slash <code>&#39;/&#39;</code>.</li>
	<li>The path does not end with a trailing <code>&#39;/&#39;</code>.</li>
	<li>The path only contains the directories on the path from the root directory to the target file or directory (i.e., no period <code>&#39;.&#39;</code> or double period <code>&#39;..&#39;</code>).</li>
</ul>

<p>Return <em>the simplified <strong>canonical path</strong></em>.</p>

<p><strong class="example">Example 1:</strong></p>
<pre>
<strong>Input:</strong> path = "/home/"
<strong>Output:</strong> "/home"
</pre>

<p><strong class="example">Example 2:</strong></p>
<pre>
<strong>Input:</strong> path = "/home//foo/"
<strong>Output:</strong> "/home/foo"
</pre>

<p><strong class="example">Example 3:</strong></p>
<pre>
<strong>Input:</strong> path = "/home/user/Documents/../Pictures"
<strong>Output:</strong> "/home/user/Pictures"
</pre>

<p><strong class="example">Example 4:</strong></p>
<pre>
<strong>Input:</strong> path = "/../"
<strong>Output:</strong> "/"
</pre>

<p><strong class="example">Example 5:</strong></p>
<pre>
<strong>Input:</strong> path = "/.../a/../b/c/../d/./"
<strong>Output:</strong> "/.../b/d"
</pre>

<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= path.length &lt;= 3000</code></li>
	<li><code>path</code> consists of English letters, digits, period <code>&#39;.&#39;</code>, slash <code>&#39;/&#39;</code> or <code>&#39;_&#39;</code>.</li>
	<li><code>path</code> is a valid absolute Unix path.</li>
</ul>
