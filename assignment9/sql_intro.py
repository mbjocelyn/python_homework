
import sqlite3


#function 1- Add a publisher
def add_publisher(conn, name):
    try:
        existing = conn.execute(
            "SELECT id FROM publishers WHERE name = ?", (name,)
        ).fetchone()

        if existing:
            print(f"Publisher '{name}' already exists.")
            return

        conn.execute(
            "INSERT INTO publishers (name) VALUES (?)", (name,)
        )
        print(f"Publisher '{name}' added.")

    except sqlite3.Error as e:
        print(f"Error adding publisher: {e}")


# fucntion 2 - Add a magazine
def add_magazine(conn, name, publisher_name):
    try:
        existing = conn.execute(
            "SELECT id FROM magazines WHERE name = ?", (name,)
        ).fetchone()

        if existing:
            print(f"Magazine '{name}' already exists.")
            return

        publisher = conn.execute(
            "SELECT id FROM publishers WHERE name = ?",
            (publisher_name,)
        ).fetchone()

        if publisher is None:
            print(f"Publisher '{publisher_name}' does not exist.")
            return

        conn.execute(
            "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",
            (name, publisher[0])
        )
        print(f"Magazine '{name}' added.")

    except sqlite3.Error as e:
        print(f"Error adding magazine: {e}")


#function 3- Add a subscriber
def add_subscriber(conn, name, address):
    try:
        existing = conn.execute(
            "SELECT id FROM subscribers WHERE name = ? AND address = ?",
            (name, address)
        ).fetchone()

        if existing:
            print(f"Subscriber '{name}' at '{address}' already exists.")
            return

        conn.execute(
            "INSERT INTO subscribers (name, address) VALUES (?, ?)",
            (name, address)
        )
        print(f"Subscriber '{name}' added.")

    except sqlite3.Error as e:
        print(f"Error adding subscriber: {e}")


#function 4-Add a subscription
def add_subscription(conn, subscriber_name, address,
                     magazine_name, expiration_date):
    try:
        subscriber = conn.execute(
            "SELECT id FROM subscribers WHERE name = ? AND address = ?",
            (subscriber_name, address)
        ).fetchone()

        magazine = conn.execute(
            "SELECT id FROM magazines WHERE name = ?",
            (magazine_name,)
        ).fetchone()

        if subscriber is None:
            print(f"Subscriber '{subscriber_name}' does not exist.")
            return

        if magazine is None:
            print(f"Magazine '{magazine_name}' does not exist.")
            return

        existing = conn.execute(
            """SELECT id FROM subscriptions
               WHERE subscriber_id = ? AND magazine_id = ?""",
            (subscriber[0], magazine[0])
        ).fetchone()

        if existing:
            print(f"Subscription for '{subscriber_name}' to "
                  f"'{magazine_name}' already exists.")
            return

        conn.execute(
            """INSERT INTO subscriptions
               (subscriber_id, magazine_id, expiration_date)
               VALUES (?, ?, ?)""",
            (subscriber[0], magazine[0], expiration_date)
        )
        print(f"Subscription for '{subscriber_name}' to "
              f"'{magazine_name}' added.")

    except sqlite3.Error as e:
        print(f"Error adding subscription: {e}")



try:
    # task 1- Connect to database
    conn = sqlite3.connect('../db/magazines.db')

    # Enable foreign keys
    conn.execute("PRAGMA foreign_keys = 1")

    #task 2 

    conn.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            id INTEGER PRIMARY KEY,
            name TEXT UNIQUE NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS magazines (
            id INTEGER PRIMARY KEY,
            name TEXT UNIQUE NOT NULL,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id) REFERENCES publishers(id)
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY,
            subscriber_id INTEGER NOT NULL,
            magazine_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id) REFERENCES subscribers(id),
            FOREIGN KEY (magazine_id) REFERENCES magazines(id)
        )
    """)

    #task 3

    #Add publishers
    add_publisher(conn, "National Geographic Partners")
    add_publisher(conn, "Condé Nast")
    add_publisher(conn, "Hearst Magazines")

    #Add magazines
    add_magazine(conn, "National Geographic",
                 "National Geographic Partners")
    add_magazine(conn, "Vogue", "Condé Nast")
    add_magazine(conn, "Cosmopolitan", "Hearst Magazines")

    #Add subscribers
    add_subscriber(conn, "Maria Garcia", "123 Main Street")
    add_subscriber(conn, "James Smith", "456 Oak Avenue")
    add_subscriber(conn, "Maria Garcia", "789 Pine Road")

    #Add subscriptions
    add_subscription(conn, "Maria Garcia", "123 Main Street",
                     "National Geographic", "2027-12-31")
    add_subscription(conn, "James Smith", "456 Oak Avenue",
                     "Vogue", "2027-06-30")
    add_subscription(conn, "Maria Garcia", "789 Pine Road",
                     "Cosmopolitan", "2027-09-30")

    # save changes
    conn.commit()

    print("\nDatabase updated successfully!")

    #task 4

    # get all subscribers
    print("\nAll subscribers:")
    cursor = conn.execute("SELECT * FROM subscribers")
    for row in cursor:
        print(row)

    #get all magazines sorted by name
    print("\nAll magazines sorted by name:")
    cursor = conn.execute(
        "SELECT * FROM magazines ORDER BY name"
    )
    for row in cursor:
        print(row)

    # Find magazines for a specific publisher
    print("\nMagazines published by Condé Nast:")
    cursor = conn.execute("""
        SELECT magazines.name
        FROM magazines
        JOIN publishers
        ON magazines.publisher_id = publishers.id
        WHERE publishers.name = ?
    """, ("Condé Nast",))

    for row in cursor:
        print(row)


except sqlite3.Error as e:
    print(f"An error occurred: {e}")

finally:
    #close database connection
    if 'conn' in locals():
        conn.close()
        print("\nDatabase connection closed.")
