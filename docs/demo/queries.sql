-- Theme preview: SQL
WITH active_users AS (
    SELECT
        u.id,
        u.email,
        COUNT(o.id) AS order_count
    FROM users AS u
    LEFT JOIN orders AS o
        ON o.user_id = u.id
       AND o.status = 'paid'
    WHERE u.active = TRUE
      AND u.created_at >= DATE '2026-01-01'
    GROUP BY u.id, u.email
)
SELECT
    id,
    email,
    order_count,
    CASE
        WHEN order_count >= 10 THEN 'vip'
        WHEN order_count >= 3 THEN 'regular'
        ELSE 'new'
    END AS segment
FROM active_users
ORDER BY order_count DESC
LIMIT 20;
