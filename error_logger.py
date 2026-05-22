import os
from datetime import datetime
from db_connector import get_connection

def log_error(error_type, attempted_data):
    """
    Acts as the system's black box. If bad data is submitted or the 
    database rejects something, it gets logged here for IT review.
    """
    os.makedirs("logs", exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 1. Log to text file (Backup)
    log_message = f"[{timestamp}] ERROR TYPE: {error_type} | DATA ATTEMPTED: {attempted_data}"
    with open("logs/error_logs.txt", "a") as f:
        f.write(log_message + "\n")
        
    # 2. Log to Database (For tracking resolution)
    try:
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            query = "INSERT INTO system_errors (error_type, attempted_data) VALUES (%s, %s)"
            cursor.execute(query, (error_type, str(attempted_data)))
            conn.commit()
            cursor.close()
            conn.close()
    except Exception as e:
        print(f"Failed to write error to database: {e}")