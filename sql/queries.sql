/*
==============================================================================
AI-First Social Feed Platform
SQL Challenge
Author: Aditya Kumar Singh
Database: PostgreSQL
==============================================================================
*/

-- ============================================================================
-- D1
-- Return the top 10 most active users in the last 7 days,
-- ranked by total interactions (views + replies + reactions).
-- ============================================================================

SELECT
    u.id,
    u.name,
    u.email,
    COUNT(i.id) AS total_interactions
FROM users u
JOIN interactions i
    ON u.id = i.user_id
WHERE i.created_at >= NOW() - INTERVAL '7 days'
GROUP BY u.id, u.name, u.email
ORDER BY total_interactions DESC
LIMIT 10;


-- ============================================================================
-- D2
-- For a given user_id, return all posts from users they interact with most,
-- ordered by interaction frequency descending,
-- limited to posts from the last 30 days.
-- ============================================================================

WITH interaction_counts AS (
    SELECT
        post_author.id AS author_id,
        COUNT(*) AS interaction_frequency
    FROM interactions i
    JOIN posts p
        ON i.post_id = p.id
    JOIN users post_author
        ON p.user_id = post_author.id
    WHERE i.user_id = :user_id
    GROUP BY post_author.id
)

SELECT
    p.id AS post_id,
    p.user_id AS author_id,
    p.content,
    p.created_at,
    ic.interaction_frequency
FROM posts p
JOIN interaction_counts ic
    ON p.user_id = ic.author_id
WHERE p.created_at >= NOW() - INTERVAL '30 days'
ORDER BY
    ic.interaction_frequency DESC,
    p.created_at DESC;


-- ============================================================================
-- D3
-- Find posts viewed more than 100 times but with zero reactions.
-- ============================================================================

SELECT
    p.id AS post_id,
    p.user_id AS author_id,
    COUNT(
        CASE
            WHEN i.interaction_type = 'view'
            THEN 1
        END
    ) AS view_count,
    p.created_at
FROM posts p
LEFT JOIN interactions i
    ON p.id = i.post_id
GROUP BY
    p.id,