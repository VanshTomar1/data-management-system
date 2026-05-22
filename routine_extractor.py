import os
import csv
from db_connector import get_connection

def generate_daily_report():
    """
    Simulates a daily operations task: extracting clean database 
    records into an Excel-friendly CSV format for management.
    """
    print("\n--- Generating Daily Employee Status Report ---")
    os.makedirs("exports", exist_ok=True)
    
    try:
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT emp_id, name, department, email, status FROM employee_records")
            records = cursor.fetchall()
            
            filepath = "exports/daily_report.csv"
            with open(filepath, "w", newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                # Write Headers
                writer.writerow(["Employee ID", "Name", "Department", "Email", "Status"])
                # Write Data
                writer.writerows(records)
                
            print(f"✅ SUCCESS: Clean data exported successfully to '{filepath}'.")
            cursor.close()
            conn.close()
    except Exception as e:
        print(f"❌ ERROR: Failed to generate report. {e}")