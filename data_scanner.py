import os
import re

patterns = {
    "Email Address": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",

    "Password": r"password\s*[:=]\s*\S+",

    "API Key": r"API_KEY\s*[:=]\s*\S+",

    "Secret Key": r"SECRET_KEY\s*[:=]\s*\S+",

    "Token": r"token\s*[:=]\s*\S+"
}


def scan_directory(directory):

    if not os.path.isdir(directory):
        print("Error: Directory does not exist!")
        return

    total_findings = 0

    print("\nStarting Data Leakage Scan...")

    for root, dirs, files in os.walk(directory):

        for filename in files:

            file_path = os.path.join(root, filename)

            try:
                with open(file_path, "r", encoding="utf-8") as file:

                    content = file.read()

                    for label, pattern in patterns.items():

                        matches = re.findall(
                            pattern,
                            content,
                            re.IGNORECASE
                        )

                        for match in matches:
                            total_findings += 1

                            print(
                                f"[ALERT] {label} detected "
                                f"in {filename}"
                            )

            except (UnicodeDecodeError, PermissionError, OSError):
                print(f"[SKIPPED] Could not read {filename}")

    print("\nScan Completed!")
    print("Total Potential Findings:", total_findings)