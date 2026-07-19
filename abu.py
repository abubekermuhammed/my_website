import sqlite3
from tabulate import tabulate

def init_db():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS students 
                      (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER)''')
    conn.commit()
    conn.close()

def save_data():
    name = input("\nየተማሪ ስም ያስገቡ: ")
    age = input("እድሜ ያስገቡ: ")
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", (name, age))
    conn.commit()
    conn.close()
    print("\n✅ ተመዝግቧል!")

def show_list():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()
    if rows:
        print("\n--- የተማሪዎች ዝርዝር ---")
        print(tabulate(rows, headers=["ID", "ስም", "እድሜ"], tablefmt="grid"))
    else:
        print("\nምንም የተመዘገበ ተማሪ የለም!")

def search_student():
    name = input("\nለመፈለግ የተማሪውን ስም ያስገቡ: ")
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()
    conn.close()
    if rows:
        print(tabulate(rows, headers=["ID", "ስም", "እድሜ"], tablefmt="grid"))
    else:
        print("\n❌ እንደዚህ አይነት ተማሪ አልተገኘም!")

def delete_data():
    target_id = input("\nለመሰረዝ የተማሪውን ID ያስገቡ: ")
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (target_id,))
    conn.commit()
    conn.close()
    print("\n⚠️ መረጃው ተሰርዟል!")

def main():
    init_db()
    while True:
        print("\n=== STUDENT DATABASE (PRO) ===")
        print("1. አዲስ መመዝገብ")
        print("2. ዝርዝር በሰንጠረዥ ማየት")
        print("3. ተማሪ መፈለግ (Search)")
        print("4. መረጃ መሰረዝ")
        print("5. መውጫ")
        
        choice = input("\nምርጫዎን ያስገቡ (1-5): ")
        
        if choice == '1': save_data()
        elif choice == '2': show_list()
        elif choice == '3': search_student()
        elif choice == '4': delete_data()
        elif choice == '5': break
        else: print("ትክክለኛ ምርጫ አላስገቡም!")

if __name__ == "__main__":
    main()


