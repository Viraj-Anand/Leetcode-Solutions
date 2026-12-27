<h2><a href="https://leetcode.com/problems/online-election">Online Election</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Votes are cast for persons <code>persons[i]</code> at times <code>times[i]</code>. Implement <code>TopVotedCandidate(persons, times)</code> and <code>q(t)</code>, which returns the person leading at time <code>t</code> (ties are won by the most recent vote).</p>

<p><strong class="example">Example:</strong></p>

<p><code>q(3) = 0, q(12) = 1, q(25) = 1</code> for <code>persons = [0,1,1,0,0,1,0]</code>, <code>times = [0,5,10,15,20,25,30]</code></p>
