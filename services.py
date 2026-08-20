from database import get_connection

def get_all_tasks():

    con = get_connection()
    cr = con.cursor()

    cr.execute("select * from tasks")
    tasks = cr.fetchall()

    con.close()
    return tasks

    
def get_task_by_id(task_id: int):

    con = get_connection()
    cr = con.cursor()

    cr.execute("select * from tasks where id = ?",
                (task_id,))
    
    task = cr.fetchone()

    con.close()
    return task


def create_task(title: str, description:str | None, completed: bool):

    con = get_connection()
    cr = con.cursor()

    cr.execute('''
        insert into tasks (title, description, completed)
        values (?,?,?)
        ''',
        (title, description, completed)
        )

    con.commit()

    task_id = cr.lastrowid

    con.close()

    return task_id





def update_task_by_id(
    task_id: int,
    title: str,
    description: str | None,
    completed: bool
):

    con = get_connection()
    cr = con.cursor()

    cr.execute('''
        update tasks set title = ?, description = ?, completed =? 
        where id = ?
        ''',
        (title, description, completed, task_id)
        )

    con.commit()

    updated = cr.rowcount

    con.close()

    return updated 

# 0 → 404 Not Found
# 1 → العملية نجحت




def delete_task_by_id(task_id: int):

    con = get_connection()
    cr = con.cursor()

    cr.execute('''
        delete from tasks where id = ?
        ''',
        (task_id,)
    )

    con.commit()

    # Number of rows affected by DELETE.
    deleted = cr.rowcount

    con.close()
    return deleted
