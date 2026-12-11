import sqlite3


conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = 1")

cursor = conn.cursor()

# Task 1
query = """
SELECT
    orders.order_id,
    SUM(products.price * line_items.quantity) AS total_price
FROM orders
JOIN line_items
    ON orders.order_id = line_items.order_id
JOIN products
    ON line_items.product_id = products.product_id
GROUP BY orders.order_id
ORDER BY orders.order_id
LIMIT 5;
"""


cursor.execute(query)


results = cursor.fetchall()

for row in results:
    print(row)


#conn.close()


#task 2
query = """
SELECT
    customers.customer_name,
    AVG(order_totals.total_price) AS average_total_price
FROM customers
LEFT JOIN (
    SELECT
        orders.customer_id AS customer_id_b,
        SUM(products.price * line_items.quantity) AS total_price
    FROM orders
    JOIN line_items
        ON orders.order_id = line_items.order_id
    JOIN products
        ON line_items.product_id = products.product_id
    GROUP BY orders.order_id
) AS order_totals
    ON customers.customer_id = order_totals.customer_id_b
GROUP BY customers.customer_id;
"""


cursor.execute(query)


results = cursor.fetchall()

for row in results:
    print(row)



#conn.close()

#task 3
with conn:
   
    cursor.execute("""
        SELECT customer_id
        FROM customers
        WHERE customer_name = 'Perez and Sons'
    """)
    customer_id = cursor.fetchone()[0]

    
    cursor.execute("""
        SELECT product_id
        FROM products
        ORDER BY price
        LIMIT 5
    """)
    product_ids = cursor.fetchall()

 
    cursor.execute("""
        SELECT employee_id
        FROM employees
        WHERE first_name = 'Miranda'
        AND last_name = 'Harris'
    """)
    employee_id = cursor.fetchone()[0]

   
    cursor.execute("""
        INSERT INTO orders (customer_id, employee_id, date)
        VALUES (?, ?, CURRENT_DATE)
        RETURNING order_id
    """, (customer_id, employee_id))

    order_id = cursor.fetchone()[0]

    
    cursor.executemany("""
        INSERT INTO line_items (order_id, product_id, quantity)
        VALUES (?, ?, ?)
    """, [
        (order_id, product_id[0], 10)
        for product_id in product_ids
    ])


cursor.execute("""
    SELECT
        line_items.line_item_id,
        line_items.quantity,
        products.product_name
    FROM line_items
    JOIN products
        ON line_items.product_id = products.product_id
    WHERE line_items.order_id = ?
""", (order_id,))

results = cursor.fetchall()

for row in results:
    print(row)

#conn.close()

#task 4 
# Task 4: Aggregation with HAVING

query = """
SELECT
    employees.employee_id,
    employees.first_name,
    employees.last_name,
    COUNT(orders.order_id) AS order_count
FROM employees
JOIN orders
    ON employees.employee_id = orders.employee_id
GROUP BY employees.employee_id
HAVING COUNT(orders.order_id) > 5;
"""

cursor.execute(query)

results = cursor.fetchall()

for row in results:
    print(row)

conn.close()