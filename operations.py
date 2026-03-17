import pyodbc
from datetime import datetime
import sys
def add_student(cursor, conn):
    try:
        full_name = input("please enter the student name :\n")
        email = input("please enter the email of the student :\n")
        created_at = datetime.now().strftime("%Y-%m-%d")
        sql = ("""IF NOT EXISTS (select 1 from tracker.student where email = ?)
                                Begin 
                                insert into tracker.student ( full_name , email , created_at)
                                output inserted.student_id, inserted.full_name, inserted.email, inserted.created_at
                                values (?,?,?)
                                End 
                                """)
        cursor.execute(sql, (email, full_name, email,created_at))
        result = cursor.fetchone()
        if result:
            conn.commit()
            print("student has added successfully...")
            print(f"""
                  Student Id - {result[0]}
                  Student name - {result[1]}
                  Student email - {result[2]}
                  Student has added at {result[3]}
                  """)
            return result[0]
        return None
        
    except Exception as e:
        raise Exception(f"there is an error you can not add student{e}")
    
    
def take_attendance(cursor):
    try :
        query = ("""select student_id, full_name from tracker.student
                            order by full_name
                            """)
        cursor.execute(query)
        result = cursor.fetchall()
        return result
    except Exception as e : 
        raise Exception(f"Error in retrieving names {e}")


def save_attendance_bulk(cursor, conn,attendance_list):
    try:
        sql_query = """
        MERGE tracker.Attendance AS Target
        USING (VALUES (?, ?, ?)) AS Source (student_id, session_date, status)
        ON Target.student_id = Source.student_id 
           AND Target.session_date = Source.session_date
        WHEN MATCHED THEN
            UPDATE SET status = Source.status
        WHEN NOT MATCHED THEN
            INSERT (student_id, session_date, status) 
            VALUES (Source.student_id, Source.session_date, Source.status);
        """

        cursor.executemany(sql_query, attendance_list)
        conn.commit()
        return True

    except Exception as e:
        print(f"Error saving attendance: {e}")
        return False
    
def get_student_report(cursor, conn ):
    try:
            
        query= """
        SELECT 
        S.student_id, 
        S.full_name, 
        COUNT(A.attendance_id) AS total_days,
        SUM(CASE WHEN A.status = 'Present' THEN 1 ELSE 0 END) AS present_days,
        (SUM(CASE WHEN A.status = 'Present' THEN 1 ELSE 0 END) * 100.0) / 
        NULLIF(COUNT(A.attendance_id), 0) AS attendance_rate
        FROM tracker.student S
        LEFT JOIN tracker.attendance A ON S.student_id = A.student_id
        GROUP BY S.student_id, S.full_name
        ORDER BY attendance_rate DESC;
                                        """
        result = cursor.execute(query)
        report_result = cursor.fetchall()
        for student in report_result:
            print(f"""
                  S.Id -{student[0]}
                  S.name - {student[1]}
                  S.total days -{student[2]}
                  S. present days - {student[3]}
                  S. attendance rate - {student[4]}
                  {"="*30}
                  """)
    except Exception as e:
        print(f"there is an error {e}")
        raise Exception
def get_student_at_risk(cursor):
    query = """ SELECT 
    S.student_id, 
    S.full_name, 
    COUNT(A.attendance_id) AS total_days,
    SUM(CASE WHEN A.status = 'Present' THEN 1 ELSE 0 END) AS present_days,
    (SUM(CASE WHEN A.status = 'Present' THEN 1 ELSE 0 END) * 100.0) / 
     NULLIF(COUNT(A.attendance_id), 0) AS attendance_rate
    FROM tracker.student S
    LEFT JOIN tracker.attendance A ON S.student_id = A.student_id
    GROUP BY S.student_id, S.full_name
    HAVING (SUM(CASE WHEN A.status = 'Present' THEN 1 ELSE 0 END) * 100.0) / 
            NULLIF(COUNT(A.attendance_id), 0) <= 75
    ORDER BY attendance_rate DESC; 
                                    """
    result = cursor.execute(query)
    result = cursor.fetchall()
    return result

""" get a report for one student like(id,name,total_days,rate) """
def get_report_for_one_student(cursor, student_id):
    while True:
        try:
            student_id = input("please enter student ID :\n")

            query = """
                    SELECT 
                    S.student_id, 
                    S.full_name,
                    COUNT(A.attendance_id) AS total_days,
                    SUM(CASE WHEN A.status = 'Present' THEN 1 ELSE 0 END) AS present_days,
                    (SUM(CASE WHEN A.status = 'Present' THEN 1 ELSE 0 END) * 100.0) / 
                    NULLIF(COUNT(A.attendance_id), 0) AS attendance_rate
                    FROM tracker.student S
                    LEFT JOIN tracker.attendance A ON S.student_id = A.student_id
                    WHERE S.student_id = ?
                    GROUP BY S.student_id, S.full_name;  
                """
                
            result = cursor.execute(query,student_id)
            result = cursor.fetchone()
            print(f"""
                  Student Id - {result[0]}
                  Student name - {result[1]}
                  Total days - {result[2]}
                  Attendance_rate {result[3]}
                  """)
            break
        except Exception as e :
            print(f"the real error is {e}")


def exit_the_programm (cuesor,conn):
    conn.close()
    sys.exit()