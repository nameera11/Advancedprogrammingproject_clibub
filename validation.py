import re
import requests

def validate_filename(filename):
    pattern = r"^MED_DATA_\d{14}\.csv$"
    return bool(re.match(pattern, filename))

def validate_file(file):
    if not validate_filename(file):
        log_error(file, "Invalid filename format")
        return False

    if "BAD" in file:
        log_error(file, "Header issue")
        return False

    return True

def log_error(filename, error):
    guid = requests.get("https://www.uuidtools.com/api/generate/v1").json()[0]
    print(f"[ERROR] {filename} | {error} | GUID: {guid}")
