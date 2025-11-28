from a import aaa
import psycopg2

def gone(id):
    b = aaa()
    try:
        with psycopg2.connect(**b) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, name, phone FROM users WHERE id=%s", (id,))
                row = cur.fetchone()
                if row:
                    print(row)
                else:
                    print("No contact with this ID")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    id = int(input("Enter ID to fetch: "))
    gone(id)
