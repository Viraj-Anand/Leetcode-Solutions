<h2><a href="https://leetcode.com/problems/insertion-sort-list">Insertion Sort List</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given the <code>head</code> of a singly linked list, sort the list using insertion sort and return the sorted list's head.</p>

<p><strong>Approach:</strong> Detach nodes one at a time and splice each into a growing sorted list behind a dummy head (stable). O(n^2) time, O(1) extra space.</p>
