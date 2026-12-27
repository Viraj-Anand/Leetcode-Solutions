<h2><a href="https://leetcode.com/problems/reconstruct-original-digits-from-english">Reconstruct Original Digits from English</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given a string <code>s</code> containing an out-of-order English representation of digits <code>0-9</code>, return <em>the digits in <strong>ascending</strong> order</em>.</p>

<p><strong>Approach:</strong> Each digit has a letter that identifies it once earlier-resolved digits are removed (z=0, w=2, u=4, x=6, g=8, then o=1, h=3, f=5, s=7, i=9).</p>
