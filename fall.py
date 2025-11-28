from a import aaa
import psycopg2

def gall():
    b = aaa()
    try:
        with psycopg2.connect(**b) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, name, phone FROM users ORDER BY name")
                rows = cur.fetchall()
                print("Total contacts:", cur.rowcount)  
                for row in rows:
                    print(row)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    gall()

