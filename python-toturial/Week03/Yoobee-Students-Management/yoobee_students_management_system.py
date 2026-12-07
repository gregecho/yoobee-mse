from Student import Student 
from DatabaseManager import DatabaseManager

def main():
    db = DatabaseManager()
    
    # Parse user's input
    command, _, args = input("""Please input one of below methods:
                            - ADD name, age, address;
                            - Remove name;
                            - SEARCH name;
                            - UPDATE id, name, age, address;
                        """).strip().partition(" ")
    command = command.upper()
    
    if command == "ADD":
        # Check for a comma to safely split parameters
        if "," not in args:
            print("Invalid format. Use: ADD name, age, address")
            return
        
        name, age, address = args.split(',')
        added_student = db.add(Student(name=name, address=address, age=age))
        print(f"Newly added: {added_student.display()}")
            
    elif command == "REMOVE":
        count_removed_students = db.remove(args)
        print(f"Remove {count_removed_students} students")
        
    elif command == "SEARCH":
        students = db.search(args)
        if students:
            for student in students:
                print(f"Found: {student.display()}")
        else:
            print("No matching students found.")
    elif command == "UPDATE":
        id, name, age, address = args.split(',')
        is_updated = db.update(Student(id=id, name=name, address=address, age=age))
        if is_updated:
            print("Updated successfully")
        else:
            print("Update failed")
    else:
        print("Invalid command. Use ADD, REMOVE, UPDATE or SEARCH.")
        
if __name__ == '__main__':
    # --- Interactive Loop Example ---
    while True:
        main()
