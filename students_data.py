import pyodbc

Server = "DESKTOP-L65HHHG"
DataBase = "master"
#connection_string
ConnStr =(
            f"Driver={{ODBC Driver 18 for SQL Server}};"
            f"Server={Server};"
            f"DataBase={DataBase};"
            "Trusted_Connection=yes;"
            "Encrypt=yes;"
            "TrustServerCertificate=yes;"
)
print("connection is done successfully ...")
conn = pyodbc.connect(ConnStr , autocommit=True)
cursor = conn.cursor()

# create database 
NewDataBase = "studentstracker"
create_database = cursor.execute(f"create database {NewDataBase} ")
print("database is created successfully ...")

conn.close()
cursor.close()

# UpDate DataBase
Server = "DESKTOP-L65HHHG"
NewDataBase = "studentstracker"
ConnStr =(
            f"Driver={{ODBC Driver 18 for SQL Server}};"
            f"Server={Server};"
            f"DataBase={NewDataBase};"
            "Trusted_Connection=yes;"
            "Encrypt=yes;"
            "TrustServerCertificate=yes;"
)

print(f"connection to '{NewDataBase}'is done successfully ...")
conn = pyodbc.connect(ConnStr , autocommit=True)
cursor = conn.cursor()

# use studentstracker database

cursor.execute(f"use {NewDataBase}")
print(f"{NewDataBase} is used successfully ...")
schema = "tracker"
cursor.execute(f"create schema {schema} ")
print(f"{schema}schema is created successfully ...")

# create student table 
cursor.execute(f"""
                    create table tracker.student(
                    student_id int identity(1,1) primary key ,
                    full_name varchar(30) not null ,
                    email varchar(100) unique ,
                    created_at date not null 
                    );
                """)
print("'student table' is created successfully ...")
# create attendance table 
cursor.execute(f"""
                    create table tracker.attendance(
                    attendance_id int identity(1,1) primary key ,
                    session_date date not null ,
                    status varchar(15) not null check (status in ('present','absent')),
                    student_id int not null ,
                    constraint fk_student_attendance foreign key (student_id)
                    references tracker.student (student_id)
                    );
                """)
print("'attendance table' is created successfully ...")
AddData = cursor.executemany("INSERT INTO tracker.student (full_name, email, created_at) values (?,?,?)",
                            [
                                ('James Smith', 'james.smith@example.com', '2024-01-10'),
                                ('Maria Garcia', 'maria.garcia@example.com', '2024-01-12'),
                                ('Robert Johnson', 'robert.johnson@example.com', '2024-01-15'),
                                ('David Miller', 'david.miller@example.com', '2024-01-20'),
                                ('Linda Davis', 'linda.davis@example.com', '2024-01-22'),
                                ('Michael Rodriguez', 'michael.rodriguez@example.com', '2024-01-25'),
                                ('Elizabeth Martinez', 'elizabeth.martinez@example.com', '2024-02-01'),
                                ('William Hernandez', 'william.hernandez@example.com', '2024-02-03'),
                                ('Barbara Lopez', 'barbara.lopez@example.com', '2024-02-05'),
                                ('Richard Gonzalez', 'richard.gonzalez@example.com', '2024-02-10'),
                                ('Susan Wilson', 'susan.wilson@example.com', '2024-02-12'),
                                ('Joseph Anderson', 'joseph.anderson@example.com', '2024-02-14'),
                                ('Jessica Thomas', 'jessica.thomas@example.com', '2024-02-18'),
                                ('Thomas Taylor', 'thomas.taylor@example.com', '2024-02-20'),
                                ('Sarah Moore', 'sarah.moore@example.com', '2024-02-22'),
                                ('Charles Jackson', 'charles.jackson@example.com', '2024-03-01'),
                                ('Karen Martin', 'karen.martin@example.com', '2024-03-04'),
                                ('Christopher Lee', 'christopher.lee@example.com', '2024-03-07'),
                                ('Nancy Perez', 'nancy.perez@example.com', '2024-03-10'),
                                ('Daniel Thompson', 'daniel.thompson@example.com', '2024-03-12'),
                                ('Lisa White', 'lisa.white@example.com', '2024-03-15'),
                                ('Matthew Harris', 'matthew.harris@example.com', '2024-03-18'),
                                ('Betty Sanchez', 'betty.sanchez@example.com', '2024-03-20'),
                                ('Anthony Clark', 'anthony.clark@example.com', '2024-03-25'),
                                ('Margaret Ramirez', 'margaret.ramirez@example.com', '2024-03-28'),
                                ('Mark Lewis', 'mark.lewis@example.com', '2024-04-01'),
                                ('Sandra Robinson', 'sandra.robinson@example.com', '2024-04-03'),
                                ('Donald Walker', 'donald.walker@example.com', '2024-04-05'),
                                ('Ashley Young', 'ashley.young@example.com', '2024-04-08'),
                                ('Steven Hall', 'steven.hall@example.com', '2024-04-10'),
                                ('Kimberly Allen', 'kimberly.allen@example.com', '2024-04-12'),
                                ('Paul Wright', 'paul.wright@example.com', '2024-04-15'),
                                ('Emily King', 'emily.king@example.com', '2024-04-18'),
                                ('Andrew Wright', 'andrew.wright@example.com', '2024-04-20'),
                                ('Donna Scott', 'donna.scott@example.com', '2024-04-22'),
                                ('Joshua Green', 'joshua.green@example.com', '2024-04-25'),
                                ('Michelle Baker', 'michelle.baker@example.com', '2024-04-28'),
                                ('Kenneth Adams', 'kenneth.adams@example.com', '2024-05-01'),
                                ('Dorothy Nelson', 'dorothy.nelson@example.com', '2024-05-03'),
                                ('Kevin Hill', 'kevin.hill@example.com', '2024-05-05'),
                                ('Carol Campbell', 'carol.campbell@example.com', '2024-05-08'),
                                ('Brian Mitchell', 'brian.mitchell@example.com', '2024-05-10'),
                                ('Amanda Carter', 'amanda.carter@example.com', '2024-05-12'),
                                ('George Roberts', 'george.roberts@example.com', '2024-05-15'),
                                ('Melissa Gomez', 'melissa.gomez@example.com', '2024-05-18'),
                                ('Edward Phillips', 'edward.phillips@example.com', '2024-05-20'),
                                ('Deborah Evans', 'deborah.evans@example.com', '2024-05-22'),
                                ('Ronald Turner', 'ronald.turner@example.com', '2024-05-25'),
                                ('Stephanie Diaz', 'stephanie.diaz@example.com', '2024-05-28'),
                                ('Timothy Parker', 'timothy.parker@example.com', '2024-06-01'),
                                ('Rebecca Cruz', 'rebecca.cruz@example.com', '2024-06-03'),
                                ('Jason Edwards', 'jason.edwards@example.com', '2024-06-05'),
                                ('Laura Collins', 'laura.collins@example.com', '2024-06-08'),
                                ('Jeffrey Stewart', 'jeffrey.stewart@example.com', '2024-06-10'),
                                ('Sharon Morris', 'sharon.morris@example.com', '2024-06-12'),
                                ('Ryan Morales', 'ryan.morales@example.com', '2024-06-15'),
                                ('Cynthia Murphy', 'cynthia.murphy@example.com', '2024-06-18'),
                                ('Jacob Rivera', 'jacob.rivera@example.com', '2024-06-20'),
                                ('Kathleen Cook', 'kathleen.cook@example.com', '2024-06-22'),
                                ('Gary Rogers', 'gary.rogers@example.com', '2024-06-25'),
                                ('Amy Morgan', 'amy.morgan@example.com', '2024-06-28'),
                                ('Nicholas Peterson', 'nicholas.peterson@example.com', '2024-07-01'),
                                ('Shirley Cooper', 'shirley.cooper@example.com', '2024-07-03'),
                                ('Eric Reed', 'eric.reed@example.com', '2024-07-05'),
                                ('Angela Bailey', 'angela.bailey@example.com', '2024-07-08'),
                                ('Stephen Bell', 'stephen.bell@example.com', '2024-07-10'),
                                ('Helen Gomez', 'helen.gomez@example.com', '2024-07-12'),
                                ('Jonathan Kelly', 'jonathan.kelly@example.com', '2024-07-15'),
                                ('Anna Howard', 'anna.howard@example.com', '2024-07-18'),
                                ('Larry Ward', 'larry.ward@example.com', '2024-07-20'),
                                ('Brenda Cox', 'brenda.cox@example.com', '2024-07-22'),
                                ('Justin Rivera', 'justin.rivera@example.com', '2024-07-25'),
                                ('Pamela Richardson', 'pamela.richardson@example.com', '2024-07-28'),
                                ('Scott Wood', 'scott.wood@example.com', '2024-08-01'),
                                ('Nicole Watson', 'nicole.watson@example.com', '2024-08-03'),
                                ('Brandon Brooks', 'brandon.brooks@example.com', '2024-08-05'),
                                ('Samantha Bennett', 'samantha.bennett@example.com', '2024-08-08'),
                                ('Benjamin Gray', 'benjamin.gray@example.com', '2024-08-10'),
                                ('Katherine James', 'katherine.james@example.com', '2024-08-12'),
                                ('Samuel Reyes', 'samuel.reyes@example.com', '2024-08-15'),
                                ('Christine Cruz', 'christine.cruz@example.com', '2024-08-18'),
                                ('Gregory Hughes', 'gregory.hughes@example.com', '2024-08-20'),
                                ('Debra Price', 'debra.price@example.com', '2024-08-22'),
                                ('Alexander Myers', 'alexander.myers@example.com', '2024-08-25'),
                                ('Rachel Long', 'rachel.long@example.com', '2024-08-28'),
                                ('Patrick Foster', 'patrick.foster@example.com', '2024-09-01'),
                                ('Carolyn Sanders', 'carolyn.sanders@example.com', '2024-09-03'),
                                ('Jack Ross', 'jack.ross@example.com', '2024-09-05'),
                                ('Janet Morales', 'janet.morales@example.com', '2024-09-08'),
                                ('Dennis Powell', 'dennis.powell@example.com', '2024-09-10'),
                                ('Catherine Sullivan', 'catherine.sullivan@example.com', '2024-09-12'),
                                ('Jerry Russell', 'jerry.russell@example.com', '2024-09-15'),
                                ('Heather Ortiz', 'heather.ortiz@example.com', '2024-09-18'),
                                ('Tyler Jenkins', 'tyler.jenkins@example.com', '2024-09-20'),
                                ('Diane Gutierrez', 'diane.gutierrez@example.com', '2024-09-22'),
                                ('Aaron Perry', 'aaron.perry@example.com', '2024-09-25'),
                                ('Ruth Butler', 'ruth.butler@example.com', '2024-09-28'),
                                ('Jose Barnes', 'jose.barnes@example.com', '2024-10-01'),
                                ('Julie Fisher', 'julie.fisher@example.com', '2024-10-03'),
                                ('Adam Henderson', 'adam.henderson@example.com', '2024-10-05')
                            ]
                            );
if __name__ == "__main__":
    try:
        cursor.execute(f"IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = '{NewDataBase}') BEGIN CREATE DATABASE {NewDataBase} END")
        print(f"Database {NewDataBase} is ready.")
    except Exception as e:
        print(f"Error: {e}")