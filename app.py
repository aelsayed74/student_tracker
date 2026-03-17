import pyodbc
from datetime import datetime
import operations

ConnStr = (
    f"Driver={{ODBC Driver 18 for SQL Server}};"
    f"Server=DESKTOP-L65HHHG;"
    f"DataBase=studentstracker;"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)
conn = pyodbc.connect(ConnStr, autocommit=True)
cursor = conn.cursor()


date_of_current_day = datetime.now()
current_day = date_of_current_day.strftime("%Y-%m-%d")

def validate_date(date = current_day):
    while True:
        try :
            date = input("please enter the date of the day with format %Y-%m-%d")
            
            if not date:
                print("now you use date of current day")
                return current_day
            date_test = datetime.strptime(date, "%Y-%m-%d")
            return date_test
        except:
            print("invalid date, please enter the date agine")
            
def start_attendance(cursor, conn):
    final_date = validate_date()
    students = operations.take_attendance(cursor)
    student_info = []
    d_status = {"P": "present" , "A" : "absent"}
    c_present = 0
    c_absent = 0
    try:
        for student in students :
            while True:
                status = input(f"please enter the status of {student[1]}\n").upper()
                if status == "P":
                    c_present += 1
                    student_info.append((student[0] , final_date, d_status["P"]))
                    break
                elif status == "A":
                    c_absent += 1
                    student_info.append((student[0] , final_date, d_status["A"]))
                    break
                else:
                    print("invalid input, please enter P for present, A for absent")
        operations.save_attendance_bulk(cursor,conn, student_info)
        print(f"""attendance has saved successfully: 
              present : {c_present}
              absent : {c_absent}
              """)
    except Exception as e:
        print(f"The real error is: {e}")


def show_at_risk_report(cursor, conn):
    print("\n" + "="*50)
    print("List of students at risk (present days < 75 %)")
    print("="*50)
    
    at_risk_students = operations.get_student_at_risk(cursor)
    
    if not at_risk_students:
        print("there is not any students at risk now !")
    else:
        print(f"{'Name':<20} | {'present days ':<12} | {'presentage %'}")
        print("-" * 50)
        for student in at_risk_students:
            name = student[1]
            present_days = student[3]
            rate = f"{student[4]:.2f}%"
            print(f"{name:<20} | {present_days:<12} | {rate}")
    
    print("="*50 + "\n")
    
print("welcome to students tracker")
print("""
      Choose the operation that you need :
        1- Add student
        2- Take attendance
        3- Report of all students
        4- Display at risk student report 
        5- Get report for one student
        6- Exit the programm 
      """)

operation = {
    "1": operations.add_student, 
    "2": start_attendance,
    "3": operations.get_student_report,
    "4": show_at_risk_report,
    "5": operations.get_report_for_one_student,
    "6": operations.exit_the_programm
}

while True:
    try:
        choice = input("please enter number of the operation that you need :")
        if choice in operation :
            operation[choice](cursor, conn)
            break
    except Exception as e:
        print(f"The real error is: {e}")
cursor.close()
conn.close()
print("Good bye")