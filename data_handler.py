from db_connector import get_connection
from error_logger import log_error

def add_employee(name, department, email, salary):
    """
    Validates data BEFORE it is allowed to touch the database.
    This prevents system crashes and maintains data integrity.
    """
    print(f"\nProcessing request to add: {name}...")
    attempted_data = {"name": name, "dept": department, "email": email, "salary": salary}
    
    # --- VALIDATION GATEWAY ---
    if "@" not in email or "." not in email:
        print(f"❌ BLOCKED: Invalid email format for {name}.")
        log_error("Validation Error: Invalid Email", attempted_data)
        return False
        
    if salary <= 0:
        print(f"❌ BLOCKED: Invalid salary (${salary}) for {name}.")
        log_error("Validation Error: Negative/Zero Salary", attempted_data)
        return False
        
    valid_departments = ["IT", "HR", "Sales", "Operations"]
    if department not in valid_departments:
        print(f"❌ BLOCKED: Unknown department '{department}'.")
        log_error("Validation Error: Invalid Department", attempted_data)
        return False

    # --- DATABASE INSERTION ---
    try:
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            query = "INSERT INTO employee_records (name, department, email, salary) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (name, department, email, salary))
            conn.commit()
            print(f"✅ SUCCESS: {name} added to the {department} department.")
            cursor.close()
            conn.close()
            return True
    except Exception as e:
        # Catch Database-level errors (like trying to add a duplicate email)
        print(f"❌ SYSTEM ERROR: Database rejected the entry.")
        log_error(f"Database Error: {str(e)}", attempted_data)
        return False