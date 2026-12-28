
-- 1. Total number of products
SELECT COUNT(*) AS total_products
FROM products;


-- 2. Average product price
SELECT ROUND(AVG(price)::numeric, 2) AS average_price
FROM products;


-- 3. Category-wise product count
SELECT category, COUNT(*) AS product_count
FROM products
GROUP BY category
ORDER BY product_count DESC;


-- 4. Top 5 expensive products
SELECT title, price
FROM products
ORDER BY price DESC
LIMIT 5;


-- 5. Products with highest ratings
SELECT title, rating_rate
FROM products
ORDER BY rating_rate DESC
LIMIT 5;


-- 6. Category-wise average price
SELECT category, ROUND(AVG(price)::numeric, 2) AS average_price
FROM products
GROUP BY category;


-- 7. Products with low ratings
SELECT title, rating_rate
FROM products
WHERE rating_rate < 3;


-- 8. Total inventory value (assuming one unit per product)
SELECT ROUND(SUM(price)::numeric, 2) AS inventory_value
FROM products;
