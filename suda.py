from supabase import create_client, Client
from dotenv import load_dotenv
from pprint import pprint
import os

# ------------------------------------------------------------
# 1️⃣ Load environment variables and connect to Supabase
# ------------------------------------------------------------
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise SystemExit("❌ Please set SUPABASE_URL and SUPABASE_KEY in your .env file")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
print("✅ Connected successfully to:", SUPABASE_URL)


# ------------------------------------------------------------
# 2️⃣ View All Records from a Table
# ------------------------------------------------------------
def view_table(table_name: str, limit: int = 10):
    print(f"\n🔍 Fetching data from table: {table_name}")
    try:
        response = supabase.table(table_name).select("*").limit(limit).execute()
        if hasattr(response, "error") and response.error:
            print("❌ Error:", response.error)
        elif hasattr(response, "data") and response.data:
            pprint(response.data)
        else:
            print("⚠️ No data found in this table.")
    except Exception as e:
        print("❌ Exception:", e)


# ------------------------------------------------------------
# 3️⃣ Query Examples for Each Table
# ------------------------------------------------------------

def get_students_by_department(dept_id: int):
    print(f"\n🎓 Students in Department ID {dept_id}:")
    res = supabase.table("student").select("*").eq("dept_id", dept_id).execute()
    pprint(res.data)

def get_teachers_by_department(dept_id: int):
    print(f"\n👨‍🏫 Teachers in Department ID {dept_id}:")
    res = supabase.table("teacher").select("*").eq("dept_id", dept_id).execute()
    pprint(res.data)

def get_classes_by_department(dept_id: int):
    print(f"\n🏫 Classes in Department ID {dept_id}:")
    res = supabase.table("class").select("*").eq("dept_id", dept_id).execute()
    pprint(res.data)

def get_attendance_by_class(class_id: int):
    print(f"\n🧾 Attendance records for Class ID {class_id}:")
    res = supabase.table("attendance").select("*").eq("class_id", class_id).execute()
    pprint(res.data)

def get_attendance_by_date(date: str):
    print(f"\n📅 Attendance on {date}:")
    res = supabase.table("attendance").select("*").eq("date", date).execute()
    pprint(res.data)


# ------------------------------------------------------------
# 4️⃣ Interactive Menu
# ------------------------------------------------------------
def main():
    while True:
        print("\n📋 === Smart Attendance Database Viewer ===")
        print("1. View Departments")
        print("2. View Teachers")
        print("3. View Students")
        print("4. View Classes")
        print("5. View Attendance")
        print("6. Get Students by Department ID")
        print("7. Get Teachers by Department ID")
        print("8. Get Classes by Department ID")
        print("9. Get Attendance by Class ID")
        print("10. Get Attendance by Date (YYYY-MM-DD)")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            view_table("department")
        elif choice == "2":
            view_table("teacher")
        elif choice == "3":
            view_table("student")
        elif choice == "4":
            view_table("class")
        elif choice == "5":
            view_table("attendance")
        elif choice == "6":
            dept_id = int(input("Enter Department ID: "))
            get_students_by_department(dept_id)
        elif choice == "7":
            dept_id = int(input("Enter Department ID: "))
            get_teachers_by_department(dept_id)
        elif choice == "8":
            dept_id = int(input("Enter Department ID: "))
            get_classes_by_department(dept_id)
        elif choice == "9":
            class_id = int(input("Enter Class ID: "))
            get_attendance_by_class(class_id)
        elif choice == "10":
            date = input("Enter Date (YYYY-MM-DD): ")
            get_attendance_by_date(date)
        elif choice == "0":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please try again.")


# ------------------------------------------------------------
# 5️⃣ Run the program
# ------------------------------------------------------------
if __name__ == "__main__":
    main()
