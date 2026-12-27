<h2><a href="https://leetcode.com/problems/push-dominoes">Push Dominoes</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>There are <code>n</code> dominoes in a line, and we place each domino vertically upright. In the beginning, we simultaneously push some of the dominoes either to the left or to the right.</p>

<p>After each second, each domino that is falling to the left pushes the adjacent domino on the left. Similarly, the dominoes falling to the right push their adjacent dominoes standing on the right.</p>

<p>When a vertical domino has dominoes falling on it from both sides, it stays still due to the balance of the forces.</p>

<p>You are given a string <code>dominoes</code> representing the initial state where <code>dominoes[i] = 'L'</code>, if the <code>i<sup>th</sup></code> domino has been pushed to the left, <code>dominoes[i] = 'R'</code>, if pushed to the right, and <code>dominoes[i] = '.'</code>, if it has not been pushed.</p>

<p>Return <em>a string representing the final state</em>.</p>
