<h2><a href="https://leetcode.com/problems/max-points-on-a-line">Max Points on a Line</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>Given an array of <code>points</code> where <code>points[i] = [xi, yi]</code>, return the maximum number of points that lie on the same straight line.</p>

<p><strong>Approach:</strong> For each point, count the other points after it by reduced direction vector <code>(dx, dy)</code> (normalised by gcd and sign, so no floats). The best count plus one is the answer. O(n^2) time.</p>
