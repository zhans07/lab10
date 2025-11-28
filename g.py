import psycopg2
from a import aaa

def deletee(n):
    """
    Delete a contact by name or phone
    Returns the number of deleted rows
    """
    sql = "DELETE FROM users WHERE name=%s OR phone=%s"
    b = aaa()
    a = 0
    try:
        with psycopg2.connect(**b) as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (n, n))
                a = cur.rowcount
            conn.commit()
    except Exception as e:
        print("Error:", e)
    return a

if __name__ == "__main__":
    n = input(" name or phone : ")
    dell = deletee(n)
    print(" deleted row:", dell)

