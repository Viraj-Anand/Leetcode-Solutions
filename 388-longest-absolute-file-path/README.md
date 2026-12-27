<h2><a href="https://leetcode.com/problems/longest-absolute-file-path">Longest Absolute File Path</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given a string describing a file system in which <code>\n</code> separates entries and <code>\t</code> encodes depth, return the length of the longest absolute path to a <em>file</em> (directories joined by <code>/</code>), or <code>0</code> if there is none. A name containing a <code>.</code> is a file.</p><pre>
<strong>Input:</strong> input = "dir\n\tsubdir1\n\tsubdir2\n\t\tfile.ext"
<strong>Output:</strong> 20
</pre><p>Approach: track the path length per depth; O(n).</p>
