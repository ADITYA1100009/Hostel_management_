import sqlite3

# Database setup
conn = sqlite3.connect('hostel.db')
c = conn.cursor()

# Tables creation
c.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    room_no INTEGER,
    payment_status TEXT DEFAULT 'Pending'
)
''')

c.execute('''
CREATE TABLE IF NOT EXISTS rooms (
    room_no INTEGER PRIMARY KEY,
    is_occupied BOOLEAN DEFAULT 0
)
''')

# Insert some rooms if not exist
def initialize_rooms():
    for r in range(1, 11):  # 10 rooms
        c.execute('INSERT OR IGNORE INTO rooms (room_no, is_occupied) VALUES (?, ?)', (r, 0))
    conn.commit()

initialize_rooms()

# Register student
def register_student():
    name = input("Enter student name: ")
    email = input("Enter student email: ")
    
    # Assign a free room
    c.execute('SELECT room_no FROM rooms WHERE is_occupied=0 LIMIT 1')
    room = c.fetchone()
    if not room:
        print("No rooms available!")
        return
    room_no = room[0]
    
    # Save student & assign room
    try:
        c.execute('INSERT INTO students (name, email, room_no) VALUES (?, ?, ?)', (name, email, room_no))
        c.execute('UPDATE rooms SET is_occupied=1 WHERE room_no=?', (room_no,))
        conn.commit()
        print(f"Student registered and assigned room number {room_no}")
    except sqlite3.IntegrityError:
        print("Error: Email already registered.")

# Make payment (simulation)
def make_payment():
    email = input("Enter your email for payment: ")
    c.execute('SELECT id, payment_status FROM students WHERE email=?', (email,))
    student = c.fetchone()
    if not student:
        print("Student not found!")
        return
    if student[1] == 'Paid':
        print("Payment already made.")
        return

    # Simulate payment success
    print("Processing payment...")
    c.execute('UPDATE students SET payment_status="Paid" WHERE email=?', (email,))
    conn.commit()
    print("Payment successful!")

# Show all students
def show_students():
    c.execute('SELECT id, name, email, room_no, payment_status FROM students')
    students = c.fetchall()
    print("\nRegistered Students:")
    for s in students:
        print(f"ID: {s[0]}, Name: {s[1]}, Email: {s[2]}, Room: {s[3]}, Payment: {s[4]}")
    print()

# Main menu
def main():
    while True:
        print("\nHostel Management System")
        print("1. Register Student")
        print("2. Make Payment")
        print("3. Show Students")
        print("4. Exit")
        choice = input("Enter choice: ")
        
        if choice == '1':
            register_student()
        elif choice == '2':
            make_payment()
        elif choice == '3':
            show_students()
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
