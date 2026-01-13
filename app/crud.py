from app.db import get_connection
import logging

def create_task(data):
    task_id = None
    error = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO tasks (title, description, due_date, status) VALUES (?, ?, ?, ?)",
            (data["title"], data["description"], data["due_date"], data["status"])
        )
        conn.commit()
        task_id = cursor.lastrowid
    
    except Exception as e:
        logging.error(f"Error while task creation - {str(e)}")
        error = str(e)
    
    finally:
        if conn:
            conn.close()
                 
    return task_id, error

def get_tasks(pk = None):
    tasks = []
    error = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        if pk:
            cursor.execute('SELECT * FROM tasks where id = ?', (str(pk),))
        else:
            cursor.execute("SELECT * FROM tasks")
        rows = cursor.fetchall()
        tasks = [dict(row) for row in rows]
    
    except Exception as e:
        logging.error(f"Error while fetching task - {str(e)}")
        error = str(e)
    
    finally:
        if conn:
            conn.close()
            
    return tasks, error

def update_task(pk: int, task):
    is_updated = False
    error = None
    conn = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        fields = []
        values = []

        if task.title is not None:
            fields.append("title = ?")
            values.append(task.title)

        if task.description is not None:
            fields.append("description = ?")
            values.append(task.description)

        if task.due_date is not None:
            fields.append("due_date = ?")
            values.append(task.due_date)

        if task.status is not None:
            fields.append("status = ?")
            values.append(task.status)

        if not fields:
            return False, "No fields provided for update"

        query = f"""
            UPDATE tasks
            SET {', '.join(fields)}
            WHERE id = ?
        """

        values.append(pk)

        cursor.execute(query, tuple(values))
        conn.commit()

        if cursor.rowcount == 0:
            return False, "Task not found"

        is_updated = True

    except Exception as e:
        logging.error(f"Error while updating task - {str(e)}")
        error = str(e)

    finally:
        if conn:
            conn.close()

    return is_updated, error



def delete_task(pk):
    is_deleted = False
    error = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("Delete FROM tasks where id = ?", (str(pk),))
        conn.commit()
        is_deleted = True
    
    except Exception as e:
        logging.error(f"Error while fetching task - {str(e)}")
        error = str(e)
    
    finally:
        if conn:
            conn.close()
            
    return is_deleted, error
