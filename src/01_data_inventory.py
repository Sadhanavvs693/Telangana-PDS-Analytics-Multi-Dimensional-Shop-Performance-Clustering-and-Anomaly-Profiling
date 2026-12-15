
from pathlib import Path

# Get the main project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset folders
folders = {
    "Card Status": PROJECT_DIR / "card_status data",
    "Transactions": PROJECT_DIR / "Transaction data",
    "FPS Locations": PROJECT_DIR / "FPS location data"
}

print("=" * 55)
print("TELANGANA PDS - DATA INVENTORY")
print("=" * 55)

total_files = 0

for category, folder in folders.items():

    csv_files = list(folder.rglob("*.csv"))

    print(f"\n{category}")
    print("-" * 40)

    print("Number of CSV files:", len(csv_files))

    total_files += len(csv_files)

    for file in sorted(csv_files):
        print(file.relative_to(PROJECT_DIR))

print("\n" + "=" * 55)
print("TOTAL CSV FILES:", total_files)
print("=" * 55)
