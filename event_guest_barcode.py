# guest_qr_generator.py
import qrcode
import csv
from pathlib import Path

# File to store guest list
GUESTS_FILE = Path("guests.csv")
QR_FOLDER = Path("qr_codes")

def ensure_files():
    """Ensure guest list CSV and qr_codes folder exist."""
    if not GUESTS_FILE.exists():
        with GUESTS_FILE.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            # Added "status" column for check-in tracking
            writer.writerow(["id", "name", "email", "status"])
    QR_FOLDER.mkdir(exist_ok=True)

def add_guest(name: str, email: str):
    """Add guest to CSV and generate QR code."""
    # Count current guests to generate ID
    with GUESTS_FILE.open("r", newline="", encoding="utf-8") as f:
        reader = list(csv.reader(f))
        guest_id = len(reader)  # auto increment ID

    with GUESTS_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        # Default status = Not Checked-In
        writer.writerow([guest_id, name, email, "Not Checked-In"])

    # QR Code data (includes ID only for scanning simplicity)
    data = f"ID:{guest_id}"
    qr = qrcode.make(data)
    qr_path = QR_FOLDER / f"{name.replace(' ', '_')}_qr.png"
    qr.save(qr_path)
    print(f"✔ Guest '{name}' added and QR saved at {qr_path}")

def list_guests():
    """Show all guests from CSV."""
    with GUESTS_FILE.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        print("\nGuest List:")
        print("-" * 60)
        for row in reader:
            print(f"{row['id']} | {row['name']} | {row['email']} | {row['status']}")
        print("-" * 60)

def check_in_guest(guest_id: str):
    """Mark a guest as Checked-In by ID."""
    rows = []
    updated = False
    with GUESTS_FILE.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    for row in rows:
        if row["id"] == guest_id:
            if row["status"] == "Checked-In":
                print(f"⚠ Guest '{row['name']}' already checked in.")
            else:
                row["status"] = "Checked-In"
                print(f"✅ Guest '{row['name']}' successfully checked in.")
            updated = True
            break

    if not updated:
        print("❌ Guest ID not found.")

    # Save back
    with GUESTS_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "email", "status"])
        writer.writeheader()
        writer.writerows(rows)

def menu():
    """Main menu."""
    ensure_files()
    while True:
        print("\n==== Event Guest QR App ====")
        print("[1] Add guest")
        print("[2] View guest list")
        print("[3] Check-in guest by ID")
        print("[4] Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            name = input("Guest name: ").strip()
            email = input("Guest email: ").strip()
            add_guest(name, email)
        elif choice == "2":
            list_guests()
        elif choice == "3":
            guest_id = input("Enter guest ID from QR: ").strip()
            check_in_guest(guest_id)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()
