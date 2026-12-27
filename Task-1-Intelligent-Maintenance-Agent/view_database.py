
from database import create_database, get_all_complaints

create_database()

records = get_all_complaints()

print("\nStored Maintenance Complaints:")

if not records:
    print("No records found.")

else:
    for record in records:
        print("\nID:", record[0])
        print("Complaint:", record[1])
        print("Category:", record[2])
        print("Priority:", record[3])
        print("Created At:", record[4])
