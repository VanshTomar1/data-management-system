from data_handler import add_employee
from routine_extractor import generate_daily_report

def run_system_simulation():
    print("=== Data Management System Initializing ===")
    
    # 1. Simulate Good Data (These should pass)
    print("\n[Phase 1: Processing Valid Data]")
    add_employee("Sarah Connor", "IT", "sarah.c@company.com", 85000)
    add_employee("John Smith", "Operations", "john.s@company.com", 60000)
    
    # 2. Simulate Bad Data (These should be blocked and logged)
    print("\n[Phase 2: Processing Invalid Data (Testing Security/Validation)]")
    add_employee("Hacker Tim", "IT", "bad-email-format", 90000) # Fails email check
    add_employee("Free Worker", "Sales", "free@company.com", -500) # Fails salary check
    add_employee("Lost Guy", "Magic", "lost@company.com", 50000) # Fails department check
    
    # 3. Simulate Duplicate Data (Database constraint check)
    print("\n[Phase 3: Testing Database Constraints]")
    # Sarah is already in the DB, this should fail the UNIQUE email rule
    add_employee("Sarah Clone", "IT", "sarah.c@company.com", 80000) 
    
    # 4. End of Day Reporting
    print("\n[Phase 4: End of Day Operations]")
    generate_daily_report()
    
    print("\n=== System Operations Complete ===")
    print("-> Check 'logs/error_logs.txt' to see the blocked attempts.")
    print("-> Check 'exports/daily_report.csv' to see the clean data extraction.")

if __name__ == "__main__":
    run_system_simulation()