import os
import sys
import re

ENABLE_DELETE_VALIDATION = os.getenv("ENABLE_DELETE_VALIDATION", "true").lower() == "true"
STRICT_MODE = os.getenv("STRICT_MODE", "false").lower() == "true"
SQL_FOLDER = os.getenv("SQL_FOLDER", "scripts")

pattern = re.compile(r"delete\s+from\s+\w+(?!.*where)", re.IGNORECASE | re.DOTALL)

def validate_sql_file(filepath):
    if not ENABLE_DELETE_VALIDATION:
        print("⚠ Validación DELETE desactivada por variable.")
        return True

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read().lower().replace("\n", " ")
        if "delete" in content:
            if pattern.search(content):
                return False
    return True

def main():
    has_error = False

    for filename in os.listdir(SQL_FOLDER):
        if filename.endswith(".sql"):
            file_path = os.path.join(SQL_FOLDER, filename)
            if not validate_sql_file(file_path):
                print(f"❌ ERROR: DELETE sin WHERE detectado en: {filename}")
                has_error = True
            else:
                print(f"✔ OK: {filename}")

    if has_error and STRICT_MODE:
        sys.exit(1)

    if has_error and not STRICT_MODE:
        print("⚠ Errors detected, but STRICT_MODE=false → pipeline continues")

    if not has_error:
        print("✅ Validación completada sin errores.")

if __name__ == "__main__":
    main()