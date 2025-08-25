print("✅ Docker container running")
print("Simulating file download and validation...")
import validation

files = ["MED_DATA_20230730153000.csv", "BAD_FILE_20230730.csv"]
for f in files:
    if validation.validate_file(f):
        print(f"{f} ✅ Valid file")
    else:
        print(f"{f} ❌ Invalid file")
print("🏁 Done.")
