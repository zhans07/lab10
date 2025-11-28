from a import aaa
import psycopg2
def iter_row(cursor, size=5):
    while True:
        rows = cursor.fetchmany(size)
        if not rows:
            break
        for row in rows:
            yield row

def gmany():
    b = aaa()
    try:
        with psycopg2.connect(**b) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, name, phone FROM users ORDER BY name")
                for row in iter_row(cur, 5): 
                    print(row)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    gmany()
