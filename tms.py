import sqlite3

DB = "transport.db"

def add_vehicle():
    name = input("Enter vehicle name: ")
    type_ = input("Enter vehicle type: ")
    number = input("Enter vehicle number: ")
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO vehicle (name, type, number) VALUES (?, ?, ?)", (name, type_, number))
    conn.commit()
    conn.close()
    print("✅ Vehicle added successfully!\n")

def view_vehicles():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM vehicle")
    for row in c.fetchall():
        print(row)
    conn.close()

def add_driver():
    name = input("Enter driver name: ")
    license_no = input("Enter license number: ")
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO driver (name, license_no) VALUES (?, ?)", (name, license_no))
    conn.commit()
    conn.close()
    print("✅ Driver added successfully!\n")

def add_trip():
    vehicle_id = input("Enter vehicle ID: ")
    driver_id = input("Enter driver ID: ")
    route = input("Enter route: ")
    date = input("Enter date (YYYY-MM-DD): ")
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO trip (vehicle_id, driver_id, route, date) VALUES (?, ?, ?, ?)", (vehicle_id, driver_id, route, date))
    conn.commit()
    conn.close()
    print("✅ Trip scheduled successfully!\n")

def main():
    while True:
        print("\n--- TRANSPORT MANAGEMENT SYSTEM ---")
        print("1. Add Vehicle")
        print("2. View Vehicles")
        print("3. Add Driver")
        print("4. Schedule Trip")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_vehicle()
        elif choice == "2":
            view_vehicles()
        elif choice == "3":
            add_driver()
        elif choice == "4":
            add_trip()
        elif choice == "5":
            print("👋 Exiting system...")
            break
        else:
            print("❌ Invalid choice. Try again!")

if __name__ == "__main__":
    main()


