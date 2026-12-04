from database import get_connection


def get_all_students():
    db_connection = get_connection()
    if db_connection is not None:
        if db_connection.is_connected():
            cur_obj=db_connection.cursor(dictionary=True)
            cur_obj.execute("select * from students")
            students=cur_obj.fetchall()
            cur_obj.close()
            db_connection.close()
    return students
# print(get_all_students())

def get_student_by_id(student_id:int):
    db_connection = get_connection()
    if db_connection is not None:
        if db_connection.is_connected():
            cur_obj=db_connection.cursor(dictionary=True)
            query="""select * from students where id=%s"""
            data=(student_id,)
            cur_obj.execute(query,data)
            student=cur_obj.fetchone()
            cur_obj.close()
            db_connection.close()
            return student
# print(get_student_by_id(1))

def create_student(name,age,email,branch):
    db_connection = get_connection()
    if db_connection is not None:
        if db_connection.is_connected():
            cur_obj=db_connection.cursor(dictionary=True)
            query="""insert into students(name,age,email,branch) values(%s,%s,%s,%s)"""
            data=(name,age,email,branch)
            cur_obj.execute(query,data)
            db_connection.commit()
            print("student added successfully")
            cur_obj.close()
            db_connection.close()
# create_student("Vijay",25,"vijay1@gmail.com","eee")

def  update_student(name,age,email,branch,student_id):
    db_connection = get_connection()
    if db_connection is not None:
        if db_connection.is_connected():
            cur_obj=db_connection.cursor(dictionary=True)
            query="""update students set name=%s,age=%s,email=%s,branch=%s
            where id=%s"""
            data=(name,age,email,branch,student_id)
            cur_obj.execute(query,data)
            db_connection.commit()
            print("student details updated")
            cur_obj.close()
            db_connection.close()
# update_student("ajay",24,"ajay@gmail.com","csm",2)

def delete_student(student_id:int):
    db_connection = get_connection()
    if db_connection is not None:
        if db_connection.is_connected():
            cur_obj=db_connection.cursor(dictionary=True)
            query="""delete from students where id=%s"""
            data=(student_id,)
            cur_obj.execute(query,data)
            db_connection.commit()
            print("student got deleted")
            cur_obj.close()
            db_connection.close()
# delete_student(1)
