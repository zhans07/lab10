import psycopg2
from a import aaa

def table():
    b = (
        """CREATE TABLE users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(30) NOT NULL,
            phone VARCHAR(20) NOT NULL,
            birthday DATE,
            adress VARCHAR(255)
        )""",
        
    )
    try:
        c = aaa()
        with psycopg2.connect(**c) as conn:
            with conn.cursor() as cur:
                for i in b:
                    cur.execute(i)
        print("Table created.")
    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

if __name__ == '__main__':
    table()
