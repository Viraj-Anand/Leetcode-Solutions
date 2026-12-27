<h2><a href="https://leetcode.com/problems/bricks-falling-when-hit">Bricks Falling When Hit</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given an <code>m x n</code> binary <code>grid</code>, where <code>1</code> represents a brick and <code>0</code> an empty space. A brick is <strong>stable</strong> if it is connected directly to the top of the grid, or adjacent (4-directionally) to at least one other stable brick.</p>

<p>You are also given an array <code>hits</code>. Each <code>hits[i] = (row<sub>i</sub>, col<sub>i</sub>)</code> erases the brick at that location (if any); every brick that becomes unstable then falls and disappears. Return an array <code>result</code> where <code>result[i]</code> is the number of bricks that fall after the <code>i<sup>th</sup></code> erasure.</p>

<p><strong>Example:</strong> grid = [[1,0,0,0],[1,1,1,0]], hits = [[1,0]] &rarr; [2]</p>
