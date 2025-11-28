import psycopg2
from a import aaa

def updatee(id, nm, ph, ad):
    """ Update user's name, phone, and adress by id """
    a = """UPDATE users
             SET name = %s,
                 phone = %s,
                 adress = %s
             WHERE id = %s"""
    b = aaa()
    try:
        with psycopg2.connect(**b) as conn:
            with conn.cursor() as cur:
                cur.execute(a, (nm, ph, ad, id))
                conn.commit()
                print("updated.")
    except Exception as error:
        print("Error:", error)

if __name__ == "__main__":
    id = int(input("id: "))
    name = input(" new name: ")
    phone = input(" new phone: ")
    adress = input("new adress: ")
    updatee(id, name, phone, adress)
