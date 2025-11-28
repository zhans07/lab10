import psycopg2
from a import aaa

def insertt(name, phone, birthday, adress):
    a = "INSERT INTO users(name, phone, birthday, adress) VALUES(%s, %s, %s, %s) RETURNING id;"
    id = None
    b = aaa()
    try:
        with psycopg2.connect(**b) as conn:
            with conn.cursor() as cur:
                
                cur.execute(a, (name, phone, birthday, adress))
                row = cur.fetchone()  
                if row:
                    id = row[0]
                conn.commit()  
    except Exception as error:
        print(error)
    return id

if __name__ == "__main__":
    
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    birthday = input("Enter birthday: ")
    adress = input("Enter adress: ")

    id = insertt(name, phone, birthday, adress)
    print("id: " + str(id))

