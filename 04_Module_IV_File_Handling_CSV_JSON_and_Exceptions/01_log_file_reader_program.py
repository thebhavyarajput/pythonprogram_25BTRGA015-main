import json
from datetime import datetime

LOG_FILENAME = "application.log"
SUMMARY_FILENAME = "log_summary.json"
VALID_LEVELS = ("INFO", "WARNING", "ERROR")


def initialize_sample_logs(filename):
    sample_lines = [
        "2026-11-17 09:00:01 [INFO] Application server started on port 8080\n",
        "2026-11-17 09:05:14 [INFO] Database connection pool initialized\n",
        "2026-11-17 09:12:40 [WARNING] High memory usage detected: 82 percent\n",
        "2026-11-17 09:18:05 [ERROR] Failed to authenticate user session 4021\n",
        "2026-11-17 09:22:33 [INFO] Scheduled backup completed successfully\n",
        "2026-11-17 09:30:19 [ERROR] Timeout while connecting to payment gateway\n",
    ]
    with open(filename, "w", encoding="utf-8") as log_file:
        log_file.writelines(sample_lines)
    print(f"Sample log file '{filename}' initialized with {len(sample_lines)} entries.")


def append_log_entry(filename):
    try:
        level = input("Enter log level (INFO / WARNING / ERROR): ").strip().upper()
        if level not in VALID_LEVELS:
            raise ValueError(f"Unsupported log level '{level}'. Choose from {VALID_LEVELS}.")
        message = input("Enter log message: ").strip()
        if not message:
            raise ValueError("Log message cannot be empty.")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"{timestamp} [{level}] {message}\n"
        with open(filename, "a", encoding="utf-8") as log_file:
            log_file.write(entry)
    except ValueError as err:
        print(f"Validation Error: {err}")
    else:
        print("Log entry appended successfully.")
    finally:
        print("Append operation completed.")


def read_full_log(filename):
    try:
        with open(filename, "r", encoding="utf-8") as log_file:
            first_line = log_file.readline()
            remaining_content = log_file.read()
    except FileNotFoundError:
        print(f"Error: Log file '{filename}' was not found.")
    else:
        if not first_line:
            print("Log file is empty.")
        else:
            print("\n--- First Log Entry (via readline) ---")
            print(first_line.strip())
            print("\n--- Full Log File Content ---")
            print((first_line + remaining_content).rstrip())
    finally:
        print("Read operation finished.")


def filter_and_summarize_logs(filename, summary_file):
    try:
        filter_level = input("Enter level to filter (INFO / WARNING / ERROR / ALL): ").strip().upper()
        if filter_level != "ALL" and filter_level not in VALID_LEVELS:
            raise ValueError(f"Invalid filter '{filter_level}'.")

        with open(filename, "r", encoding="utf-8") as log_file:
            lines = log_file.readlines()
    except FileNotFoundError:
        print(f"Error: Cannot analyze '{filename}' because the file does not exist.")
    except ValueError as err:
        print(f"Input Error: {err}")
    else:
        counts = {lvl: 0 for lvl in VALID_LEVELS}
        matched_entries = []

        for line in lines:
            stripped = line.strip()
            for lvl in VALID_LEVELS:
                if f"[{lvl}]" in stripped:
                    counts[lvl] += 1
                    if filter_level in ("ALL", lvl):
                        matched_entries.append(stripped)

        print(f"\nMatched Entries ({len(matched_entries)}):")
        for item in matched_entries:
            print(f"  {item}")

        summary_payload = {
            "log_file": filename,
            "total_lines": len(lines),
            "level_counts": counts,
            "filtered_level": filter_level,
            "matched_count": len(matched_entries),
        }
        with open(summary_file, "w", encoding="utf-8") as json_out:
            json.dump(summary_payload, json_out, indent=4)
        print(f"\nSummary exported to '{summary_file}': {counts}")
    finally:
        print("Log analysis step completed.")


while True:
    print("\n--- Log File Reader Menu ---")
    print("1. Initialize Sample Log File")
    print("2. Append New Log Entry")
    print("3. Read Full Log File")
    print("4. Filter Logs and Export JSON Summary")
    print("5. Exit")

    choice = input("Select an option (1-5): ").strip()

    if choice == "1":
        initialize_sample_logs(LOG_FILENAME)
    elif choice == "2":
        append_log_entry(LOG_FILENAME)
    elif choice == "3":
        read_full_log(LOG_FILENAME)
    elif choice == "4":
        filter_and_summarize_logs(LOG_FILENAME, SUMMARY_FILENAME)
    elif choice == "5":
        print("Exiting Log File Reader.")
        break
    else:
        print("Invalid selection. Please choose 1 to 5.")
