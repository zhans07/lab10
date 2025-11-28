import csv
from b import insertt

def csvv(n):
    with open(n, newline='') as csvfile:
        a = csv.DictReader(csvfile)  
        for i in a:
            name = i['name']
            phone = i['phone']
            birthday = i['birthday']
            adress = i['adress']
            insertt(name, phone, birthday, adress)  

if __name__ == "__main__":
    csvv("c.csv")
    print("entered")
