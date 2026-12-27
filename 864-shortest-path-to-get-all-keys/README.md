<h2><a href="https://leetcode.com/problems/shortest-path-to-get-all-keys">Shortest Path to Get All Keys</a></h2> <img src='https://img.shields.io/badge/Difficulty-Hard-red' alt='Difficulty: Hard' /><hr><p>You are given an <code>m x n</code> grid: <code>'.'</code> is an empty cell, <code>'#'</code> a wall, <code>'@'</code> the start, lowercase letters are keys and uppercase letters are locks. Each move goes one cell in a cardinal direction; you cannot walk through a wall or through a lock without its key. Return <em>the lowest number of moves to acquire all keys</em>, or <code>-1</code> if impossible.</p>

<p><strong>Example:</strong> <code>grid = ["@.a..","###.#","b.A.B"]</code> gives <code>8</code>.</p>

<p><strong>Constraints:</strong> <code>1 &lt;= m, n &lt;= 30</code>; one start; between 1 and 6 keys, each with exactly one lock.</p>
