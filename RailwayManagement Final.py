
# CONNECT DATABASE

import mysql.connector as mydb

passwd = input("PC DATABASE PASSWORD : ")

#ADMIN and CITIZEN portal management

verify = int(input("HOW DO YOU WANT TO PROCEED: \n \n as CITIZEN : 1 \n as ADMIN : 2 \n > Enter your choice here : "))

# Connect admin database

savedPass=passwd

def connectDB():

    connect = mydb.connect(
    host="localhost",
    user="root",
    passwd=passwd,
    )

    cursor=connect.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS demo_db")
    cursor.execute("CREATE DATABASE IF NOT EXISTS users")

    

# Now connecting my_db

    con = mydb.connect(
        host="localhost",
        user="root",
        passwd=savedPass,
        database="demo_db"
    )

    log = mydb.connect(
        host="localhost",
        user="root",
        passwd=savedPass,
        database="users"
    )

    logcur=log.cursor()
    
    createLoginTable= 'CREATE TABLE IF NOT EXISTS logins(name VARCHAR(50),password INT)'
    logcur.execute(createLoginTable)
    
    return con,log

# Create train database

def create_database():
    

    con = connectDB()[1]
    cur = con.cursor()


# Create database if not exist
    
    scheduled_trains_table = '''CREATE TABLE IF NOT EXISTS trains(
    train_no INT,
    train_name VARCHAR(50),
    origin VARCHAR(50),
    destination VARCHAR(50),
    total_seats INT,
    available_seats INT
    )'''
    cur.execute(scheduled_trains_table)

#--PERMANENTLY SAVE THE DATA
    con.commit()
#--------------------------

    if con.is_connected():
        cur.close()
        con.close()


def admin_opt():


    while True:
        print("\n")
        print("===========>>>>> WELCOME ADMIN <<<<<<=================")
        print("\n")
        print("\n")
        ch = int(input(" ADD TRAIN : 1 \n VIEW TRAIN : 2 \n DELETE TRAIN : 3 \n Exit : 4 \n > Enter choice :: "))
        print("\n")
    
        if ch == 1:
            Add_Train()
        if ch == 2:
            View_Train()
        if ch == 3:
            Delete_Train()
        if ch == 4:
            print("Terminating programme \n")
            break




#ADD Table
def Add_Train():
    con = connectDB()[1]
    cur = con.cursor()
    
    train_no = int(input("> Enter train number : "))
    train_name = input("> Enter train name : ")
    origin = input("> Enter origing station : ")
    destination = input("> Enter destination station : ")
    total_seats = int(input("> Enter total seats : "))
    available_seats = int(input("> Enter available seats : "))

    query = "INSERT INTO trains VALUES (%s,%s,%s,%s,%s,%s)"
    data = (train_no,train_name,origin,destination,total_seats,available_seats)
    cur.execute(query,data)
    con.commit()
    print("\n train added successfully \n")

#********************** ADD THIS IN CITIZEN SECTION AFTERWARDS **************************

def View_Train():
    con = connectDB()[1]
    cur = con.cursor()
    cur.execute("SELECT * FROM trains")
    records = cur.fetchall()
    
    if len(records) == 0:
        print("no records found \n")
    else:
        print("\n")
        print("========------TRAIN-RECORD------==========")
        print("\n")
        
#JUST SOME FORMATTING OF TABLE FOR IT TO LOOK GOOD

        print(" ____________________________________________________________________________________________________________________________________ ")
        print("|     TRAIN NO.      |      Train Name    |       Origin    |       Destination    |       Total Seats    |       Available Seats    |")
        print("|~~~~~~~~~~~~~~~~~~~~|~~~~~~~~~~~~~~~~~~~~|~~~~~~~~~~~~~~~~~|~~~~~~~~~~~~~~~~~~~~~~|~~~~~~~~~~~~~~~~~~~~~~|~~~~~~~~~~~~~~~~~~~~~~~~~~|")
        
        l=0
        for i in records:
            m=0
            for j in i:
                decorate = len(str(records[l][m]))
                if decorate%2 != 0:
                    c = (15 - decorate)/2
                    c+=2
                    gap = int(c)*" "
                    print(gap,records[l][m],gap,end="")
                if decorate%2 == 0:
                    c = (16 - decorate)/2
                    c+=1
                    gap = int(c)*" "
                    print(gap,records[l][m],gap,end="")

                m+=1
                if m == 6:
                    l+=1
                    print("\n")
            
        print("|____________________|____________________|_________________|______________________|______________________|__________________________|")
        print("\n")
    con.close()
    cur.close()

def Delete_Train():
    con = connectDB()[1]
    cur = con.cursor()
    train_no = int(input("> Enter Train number to be deleted : "))
    cur.execute("DELETE FROM trains WHERE train_no=%s",(train_no,))
    con.commit()

#cross checking 
    if cur.rowcount > 0:
        print("Train record deleted successfully \n")
    else:
        print("Train not found \n")

def Search_Train():
    con = connectDB()[1]
    cur = con.cursor()

    train_no = int(input("> Enter Train number to search : "))
    cur.execute("SELECT * FROM trains WHERE train_no=%s",(train_no,))
    record = cur.fetchone()
    if record:
        print("Train Found \n")
        print("Train no. : ",record[0])
        print("Train name : ",record[1])
        print("Origin Station : ",record[2])
        print("Destination : ",record[3])
        print("Total seats : ",record[4])
        print("Available seats : ",record[5],"\n")

if verify==2:
    admPass=input("ENTER OFFICIAL PASSWORD :: ")
    if admPass == "htmlcssjs6":
        create_database()
        admin_opt()


#___________________________________________ ADMIN SECTION OVER ___________________________________________________________


def Citizen_login():



    return logcur

def Citizen():
    print("\n")
    print("___________ >>>>> INDIAN RAILWAY WELCOMES YOU <<<<<< _______________")
    print("\n")

    login = int(input("LOGIN -> 1 / CREATE ACCOUNT -> 2 :: "))
    

    _,a=connectDB()
    
    
    if login == 1:
        name = input("enter your name : ")
        logpass = int(input("Enter your password : "))

        cur = a.cursor()
        cur.execute("SELECT * FROM logins")

        records = cur.fetchall()
        for i in records:
            if i[0]==name and i[1]==logpass:
                print(" verified")
    else:
        print("verification failed")
                
    if login == 2:
        name = input("enter your name : ")
        logpass = int(input("Enter your password : "))

        cur = a.cursor()
        query = "INSERT INTO logins VALUES (%s, %s)"
        data = (name,logpass)
        cur.execute(query,data)
        a.commit()
        
        print("Data inserted successfully!")
        Citizen()
    else;
    print("enter valid details")
            
        
    while True:
        choice=int(input(">>> Select A Service <<< \n \n View All Trains : 1 \n Search Train : 2 \n Exit : 3 \n > Enter Your choice :: "))
        print("\n")
        if choice == 1:
            View_Train()
        if choice == 2:
            Search_Train()
        if choice == 3:
            print("Exiting programme \n")
            break

if verify == 1:
    Citizen() 
