import mysql.connector as s
import tabulate
mycon=s.connect(host='localhost',user='root',passwd='sql123')
print('''

██████╗  █████╗  █████╗ ██╗  ██╗      ███╗   ███╗███████╗     ██████╗██╗  ██╗ █████╗  ██╗       ██╗
██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝      ████╗ ████║██╔════╝    ██╔════╝██║  ██║██╔══██╗ ██║  ██╗  ██║
██████╦╝██║  ██║██║  ██║█████═╝       ██╔████╔██║█████╗      ╚█████╗ ███████║██║  ██║ ╚██╗████╗██╔╝
██╔══██╗██║  ██║██║  ██║██╔═██╗       ██║╚██╔╝██║██╔══╝       ╚═══██╗██╔══██║██║  ██║  ████╔═████║ 
██████╦╝╚█████╔╝╚█████╔╝██║ ╚██╗      ██║ ╚═╝ ██║███████╗    ██████╔╝██║  ██║╚█████╔╝  ╚██╔╝ ╚██╔╝ 
╚═════╝  ╚════╝  ╚════╝ ╚═╝  ╚═╝      ╚═╝     ╚═╝╚══════╝    ╚═════╝ ╚═╝  ╚═╝ ╚════╝    ╚═╝   ╚═╝  
''')


def create_database():
    cur=mycon.cursor()
    cur.execute('create database IF NOT EXISTS project ')
    cur.execute('use project')
    
    cur.execute('create table if not exists shows(Show_ID INT primary key,\
                Show_name varchar(200),Screen char(2),\
                Start_Time time,Duration time, Date date) ')
    cur.execute("INSERT  INTO Shows VALUES\
               (1001, 'The Shawshank Redemption', 'S1', '10:00:00', '02:22:00', '2024-01-01'),\
               (1002, 'The Dark Knight', 'S2', '13:00:00', '02:32:00', '2024-09-016'),\
               (1003, 'Inception', 'S3', '16:00:00', '02:28:00', '2023-12-11'),\
               (1004, 'Forrest Gump', 'S4', '19:00:00', '02:22:00', '2023-11-24'),\
               (1005, 'The Godfather', 'S1', '09:00:00', '02:55:00', '2024-10-15')")
    
    cur.execute('create table if not exists user(Email_ID varchar(70) primary key check(Email_ID like "_%@_%.com"),\
                User_Name varchar(200),Password varchar(120))')
    
    
    cur.execute('create table if not exists seats(Seats char(2))')
    cur.execute('select * from seats')
    data=cur.fetchall()
    r=cur.rowcount
    if r==15:
        pass
    else:
        cur.execute('insert into seats values("A1")')
        cur.execute('insert into seats values("A2")')
        cur.execute('insert into seats values("A3")')
        cur.execute('insert into seats values("A4")')
        cur.execute('insert into seats values("A5")')
        cur.execute('insert into seats values("B1")')
        cur.execute('insert into seats values("B2")')
        cur.execute('insert into seats values("B3")')
        cur.execute('insert into seats values("B4")')
        cur.execute('insert into seats values("B5")')
        cur.execute('insert into seats values("C1")')
        cur.execute('insert into seats values("C2")')
        cur.execute('insert into seats values("C3")')
        cur.execute('insert into seats values("C4")')
        cur.execute('insert into seats values("C5")')
    cur.execute('CREATE TABLE if not exists booking(select * from shows,seats)')
    mycon.commit()


def Add_Show():
    cur=mycon.cursor()
    showid=int(input("Enter show ID\t\t\t: "))
    cur.execute(f'select * from booking where Show_ID={showid}')
    data=cur.fetchall()
    if data:
        print('Movie already present.')
    else:
        name=input("Enter show name\t\t\t: ")
        screen=input("Enter screen number\t\t: ")
        screen=screen.upper()
        start=input("Enter start time (24hr format)\t: ")
        duration=input("Enter duration (HH:MM:SS)\t: ")
        date=input("Enter date (YYYY-MM-DD)\t\t: ")
        cur.execute(f'INSERT INTO shows VALUES\
                    ("{showid}","{name}","{screen}","{start}","{duration}","{date}")')
        cur.execute(f'INSERT INTO BOOKING(Show_ID,Show_name,Screen,Start_Time,Duration,Date,Seats) select * from shows,seats where Show_ID={showid}')
        mycon.commit()
        print("Show has been added")

    
def create_booking_table():
    cur=mycon.cursor()
    cur.execute('select * from booking')
    data=cur.fetchall()
    if data:
        pass
    else:
        cur.execute('insert into booking (select * from shows,seats)')
    cur=mycon.cursor()
    cur.execute('select * from booking')
    data=cur.fetchall()
    for elem in data:
        if len(elem)==9:
            pass
        else:
            cur=mycon.cursor()
            cur.execute('alter table booking add Status varchar(6) DEFAULT NULL')
            cur.execute('alter table booking add Email_ID varchar(120) DEFAULT NULL')
            mycon.commit()
        break
    mycon.commit()

    
def Add_User():
    cur=mycon.cursor()
    ID=input("Enter E-Mail ID\t> ")
    ID=ID.lower()
    if Email_Validate(ID)==False:
        return
    else:
        cur.execute(f'select * from user where Email_ID="{ID}"')
        data=cur.fetchall()
        if data:
            print('Email ID already present.')
        else:
            name=input('Enter User name\t> ')
            SPECIAL="!@#$%^&*(),.?<>:;[]{}|"
            CHARS='QWERTYUIOPLKJHGFDSAZXCVBNM'
            chk1=False
            chk2=False
            while True:
                pwd=input("Enter password(Password must have atleast 1 uppercase letter, 1 special character and Minimum length of 7)\t>")
                for char in pwd:
                    if char in SPECIAL:
                        chk1=True
                        break
                for char in pwd:
                    if char in CHARS:
                        chk2=True
                        break   
                if len(pwd)<7:
                    print('Invalid password. Minimum characters - 7')
                elif  chk1==False:
                    print('Invalid password. Atleast 1 special character required')
                elif chk2==False:
                    print('Invalid password. Atleast 1 uppercase letter required')
                else:
                    cur.execute(f'insert into user values("{ID}","{name}","{pwd}")')
                    print('User successfully created!')
                    break
    mycon.commit()

def Del_Show():
    cur=mycon.cursor()
    delt=input("Enter Show ID to be deleted\t: ")
    cur.execute(f'select * from booking WHERE SHOW_ID = "{delt}"')
    data=cur.fetchall()
    r=cur.rowcount
    if r==0:
        print('Show not available')
    else:
        cur.execute(f'DELETE FROM shows WHERE SHOW_ID = "{delt}"')
        cur.execute(f'DELETE FROM BOOKING WHERE SHOW_ID = "{delt}"')
        print("Show has been deleted")
    mycon.commit()

def Display_Shows():
    cur=mycon.cursor()
    cur.execute('select * from shows')
    data=cur.fetchall()
    r=cur.rowcount
    if r==0:
        print('No Shows available yet')
    else:
        hdr=['Show ID','Show Name','Screen','Start Time','Duration','Date']
        print(tabulate.tabulate(data,hdr,tablefmt='grid'))

def Book_Show():
    create_booking_table()
    cur=mycon.cursor()
    cur.execute('select * from shows')
    data=cur.fetchall()
    if data:
        try:
            while True:
                UID=input('Enter your Email ID\t: ')
                UID=UID.lower()
                cur1=mycon.cursor()
                cur1.execute(f'select * from User where Email_ID="{UID}"')
                data1=cur1.fetchall()
                if data1:
                    pass
                else:
                    print('Invalid Email ID. User not found. Kindly make a profile.')
                    break
                show_ID=input('Enter the Show ID of the show you would like to watch\t: ')
                date=input('Enter the date of the show(YYYY-MM-DD)\t: ')
                cur.execute(f'select Show_ID,Show_name,Screen,Start_time,Duration,Date,Seats\
                            from booking where Show_ID="{show_ID}" and Date="{date}" and Status IS NULL order by Show_ID,seats')
                data=cur.fetchall()
                if data:
                    hdr=['Show ID','Show Name','Screen','Start Time','Duration','Date','Available Seats']
                    print(tabulate.tabulate(data,hdr,tablefmt='grid'))
                    n=int(input('Enter the number of seats you want to book'))
                    i=0
                    cur1=mycon.cursor()
                    cur1.execute(f'select Seats from booking where Status IS NULL and Show_ID="{show_ID}" and Date="{date}"')
                    data1=cur1.fetchall()
                    if n>len(data1):
                        print('Number of seats exceeds available seats.')
                        break
                    else:
                        while i<n:
                            seat_input=input('Enter the seat you would like to book')
                            if (seat_input.upper(),) not in data1:
                                print('Invalid seat entry')
                            else:
                                cur1.execute(f'update booking set Status="Booked" where Show_ID="{show_ID}" and Date="{date}" and \
                                             seats="{seat_input}" and Email_ID IS NULL')
                                cur1.execute(f'update booking set Email_ID="{UID}" where Show_ID="{show_ID}" and Date="{date}" and \
                                             seats="{seat_input}" and Email_ID IS NULL')
                                data1.remove((seat_input.upper(),))
                                i+=1
                        print('Booking successfully done!')
                        mycon.commit()
                        break
                else:
                    print('No movies found')
                    break
        except:
            print('Invalid Entry')
    else:
        print('No shows available')

def Update_Show():
    cur=mycon.cursor()
    showid=int(input("Enter show ID\t: "))
    cur.execute(f'select * from shows where Show_ID={showid}')
    data=cur.fetchall()
    r=cur.rowcount
    if r==0:
        print('Show not available')
    else:
        screen=input("Enter screen number to be changed to\t: ")
        screen=screen.upper()
        cur.execute(f'UPDATE shows SET Screen="{screen}" WHERE Show_ID={showid}')
        cur.execute(f'UPDATE Booking SET Screen="{screen}" WHERE Show_ID={showid}')
        print("Show has been updated")
    mycon.commit()


def Display_profile():
    cur=mycon.cursor()
    eID=input("Enter Email ID\t: ")
    eID=eID.lower()
    cur.execute(f"SELECT * FROM user WHERE Email_ID='{eID}'")
    result=cur.fetchall()
    hdr=['Email ID','Username','Password']
    if result:
        print(tabulate.tabulate(result,hdr,tablefmt='grid'))
    else:
        print('User not found. Kindly create your profile.')

def Receipt():
    cur=mycon.cursor()
    UID=input('Enter your Email ID')
    UID=UID.lower()
    cur.execute(f'select Show_ID,Show_name,Screen,Start_time,Duration,Date,Seats\
                        from booking where Email_ID="{UID}" order by Show_ID,seats')
    data=cur.fetchall()
    if data:
        hdr=['Show_ID','Show_Name','Screen','Start_Time','Duration','Date','Seats']
        print(tabulate.tabulate(data,hdr,tablefmt='grid'))
    else:
        print('No booking done')



def Booking_Status():
    cur=mycon.cursor()
    cur.execute('select * from booking order by Show_ID,seats')
    data=cur.fetchall()
    if data:
        if len(data[0])==7:
            hdr=['Show ID','Show Name','Screen','Start Time','Duration','Date','Seats']
        else:
            hdr=['Show ID','Show Name','Screen','Start Time','Duration','Date','Seats','Status','Email ID']
        print(tabulate.tabulate(data,hdr,tablefmt='grid'))
    else:
        print('No booking done yet')



def Cancel_Booking():
    cur=mycon.cursor()
    EID=input('Enter your Email ID')
    EID=EID.lower()
    cur.execute(f'select * from user where Email_ID="{EID}"')
    data=cur.fetchall()
    if data:
        cur.execute(f'update booking set Status = NULL where Email_ID="{EID}"')
        cur.execute(f'update booking set Email_ID = NULL where Email_ID="{EID}"')
        print('Booking Cancelled')
    else:
        print('No booking found')



def Email_Validate(Email_ID):
    try:
        chk=0
        c=0
        while True:
            if Email_ID[-1]=='m' and Email_ID[-2]=='o' and Email_ID[-3]=='c' and Email_ID[-4]=='.':
                if Email_ID[-5]!='@' and Email_ID[0]!='@':
                    chk=1
                else:
                    chk=0
            if chk==1:
                for char in Email_ID:
                    if char=='@':
                        c+=1
                if c==1:
                    break
                else:
                    chk=0
            else:
                print('Please Enter a valid email')
                return False
            if chk==0:
                print('Please Enter a valid email')
                return False
    except IndexError:
        print("Please Enter a valid email")
        return False



create_database()
print('WELCOME TO BOOKMESHOW.COM')
while True:
    ch=input("""Enter your choice:
    1.Admin
    2.User
    > """)
    if ch=='1':
        ID='1234'
        AID=input('Enter Admin ID\t: ')
        if ID==AID:
            print('Access Granted')
            while True:
                chA=input("""Enter your choice:
                1.Add Show
                2.Display Show
                3.Delete Show
                4.Update Show
                5.Booking Status
                6.Change Entry
                > """)
                if chA=='1':
                    Add_Show()
                elif chA=='3':
                    Del_Show()
                elif chA=='4':
                    Update_Show()
                elif chA=='6':
                    break
                elif chA=='5':
                    Booking_Status()
                elif chA=='2':
                    Display_Shows()
                else:
                    print('Invalid Entry')
        else:
            print('Incorrect ID. Access Denied')
    elif ch=='2':
        while True:
            chU=input("""Enter your choice:
            1.Add User
            2.Display Shows
            3.Book Show
            4.Cancel Booking
            5.Change Entry
            6.Display Profile
            7.Print Receipt
            8.Exit
            > """)
            if chU=='1':
                Add_User()
            elif chU=='2':
                Display_Shows()
            elif chU=='3':
                Book_Show()
            elif chU=='4':
                Cancel_Booking()
            elif chU=='5':
                break
            elif chU=='6':
                Display_profile()
            elif chU=='7':
                Receipt()
            elif chU=='8':
                print('Thank you for using BOOKMESHOW.COM!')
                exit()
            else:
                print('Invalid Choice')
    else:
        print('Invalid Choice')
