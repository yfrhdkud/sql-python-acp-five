import sqlite3

conn = sqlite3.connect('sales.db')
conn.execute("DROP TABLE IF EXISTS Salesman;")
conn.execute("DROP TABLE IF EXISTS Customer;")

conn.execute('''
CREATE TABLE IF NOT EXISTS Salesman (
    salesman_id INTEGER PRIMARY KEY,
    S_name TEXT NOT NULL,
    S_email TEXT UNIQUE,
    S_city TEXT
)
''')

conn.execute("""
INSERT INTO Salesman (salesman_id,S_name, S_email, S_city) VALUES
    (1,'Elon Musk', 'elon@example.com', 'Los Angeles'),
    (2,'Jeff Bezos', 'jeff@example.com', 'Seattle'),
    (3,'Bill Gates', 'bill@example.com', 'Seattle'),
    (4,'Warren Buffett', 'warren@example.com', 'Omaha'),
    (5,'Mark Zuckerberg', 'mark@example.com', 'Palo Alto');
""")


conn.execute('''
CREATE TABLE IF NOT EXISTS Customer (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    C_name TEXT NOT NULL,
    C_email TEXT UNIQUE,
    C_city TEXT,
    salesman_id INTEGER,
    FOREIGN KEY (salesman_id) REFERENCES Salesman(salesman_id)
)
''')

conn.execute("""
INSERT INTO Customer (C_name, C_email, C_city, salesman_id) VALUES
    ('Tom Cruise', 'tom@example.com', 'Los Angeles', 1),
    ('Scarlett Johansson', 'scarlett@example.com', 'Stockholm', 1),
    ('Leonardo DiCaprio', 'leo@example.com', 'Paris', 2),
    ('Jennifer Lawrence', 'jennifer@example.com', 'New York', 3),
    ('Chris Hemsworth', 'chris@example.com', 'Chicago', 3),
    ('Emma Watson', 'emma@example.com', 'Palo Alto', 4),
    ('Robert Downey Jr.', 'robert@example.com', 'Seattle', 2),
    ('Taylor Swift', 'taylor@example.com', 'Nashville', 5),
    ('Ariana Grande', 'ariana@example.com', 'Rome', 5),
    ('Beyoncé Knowles', 'beyonce@example.com', 'Cape Town', 2);
""")

inner_join = conn.execute("""
SELECT Customer.C_name, Salesman.S_name
FROM Customer
LEFT JOIN Salesman
ON Customer.salesman_id = Salesman.salesman_id;
""")

for row in inner_join.fetchall():
    print(row)

left_join = conn.execute("""
SELECT * FROM Customer
LEFT JOIN Salesman ON Customer.C_city = Salesman.S_city
UNION
SELECT * FROM Salesman
LEFT JOIN Customer ON Customer.C_city = Salesman.S_city
""")

for row in left_join.fetchall():
    print(row)



conn.commit()
conn.close()