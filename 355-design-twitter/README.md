<h2><a href="https://leetcode.com/problems/design-twitter">Design Twitter</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-yellow' alt='Difficulty: Medium' /><hr><p>Design a simplified version of Twitter where users can post tweets, follow/unfollow another user, and see the <code>10</code> most recent tweets in the user's news feed.</p>

<p>Implement the <code>Twitter</code> class:</p>
<ul>
<li><code>Twitter()</code> Initializes your twitter object.</li>
<li><code>void postTweet(int userId, int tweetId)</code> Composes a new tweet with ID <code>tweetId</code> by the user <code>userId</code>.</li>
<li><code>List&lt;Integer&gt; getNewsFeed(int userId)</code> Retrieves the <code>10</code> most recent tweet IDs in the user's news feed (own tweets and tweets of followees), ordered from most recent to least recent.</li>
<li><code>void follow(int followerId, int followeeId)</code> The user <code>followerId</code> started following the user <code>followeeId</code>.</li>
<li><code>void unfollow(int followerId, int followeeId)</code> The user <code>followerId</code> started unfollowing the user <code>followeeId</code>.</li>
</ul>
