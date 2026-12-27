import sqlite3
import json
from datetime import datetime

from classifier import classify_complaint
from database import create_database, insert_complaint


def main():

    # Initialize database
    create_database()

    # Get complaint from user
    complaint = input("\nEnter maintenance complaint: ").strip()

    # Validate input
    if not complaint:
        print("Complaint cannot be empty.")
        return

    print("\nComplaint received successfully!")

    # Classify complaint using Gemini
    print("\nAnalyzing complaint using Gemini AI...")

    result = classify_complaint(complaint)

    # Handle classification failure
    if result is None:
        print("\nUnable to classify complaint.")
        print("Please try again after some time.")
        return

    # Display classification
    print("\nClassification Result:")
    print("Category:", result.category)
    print("Priority:", result.priority)

    # Create structured JSON output
    output = {
        "complaint": complaint,
        "category": result.category,
        "priority": result.priority,
        "created_at": datetime.now().isoformat()
    }

    # Display JSON output
    print("\nStructured JSON Output:")
    print(json.dumps(output, indent=4))

    # Save JSON output
    try:
        with open("outputs/sample_output.json", "w", encoding="utf-8") as file:
            json.dump(output, file, indent=4)

        print("\nJSON output saved successfully!")

    except OSError as e:
        print(f"\nUnable to save JSON output: {e}")
        return

    # Save complaint to SQLite database
    try:
        insert_complaint(
            complaint,
            result.category,
            result.priority,
            output["created_at"]
        )

    except sqlite3.Error as e:
        print(f"Database error: {e}")


if __name__ == "__main__":
    main()
