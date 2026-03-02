# Homework 8, Task 3
#
# This script implements a parser for log records. 
# Parser counts number of log records by level ('INFO', 'ERROR', 'DEBUG', 'WARNING')
# Optionally parser can return detailed records of specified level
# Script should be launched via CLI.
# 
# Usage:
#  python main.py <path_to_log_file> [<log_level>]
#
# Examples:
#  python main.py logs.txt
#  python main.py logs.txt ERROR

# Import sys to work with CLI calls and Counter to conveniently count number of records
import sys
from collections import Counter

# Define levels as constant, because they are standard for working with these logs
LEVELS = ('INFO', 'ERROR', 'DEBUG', 'WARNING')

# Define function to parse fields values from string
def parse_log_line(line: str) -> dict:
    # Strip string (log record) and split it by any space character(s) into 4 parts
    splited_line = line.strip().split(maxsplit=3)

    # Check if log record has correct format
    if len(splited_line) < 4:
        raise ValueError(f'Invalid log line format: {line!r}')
    
    # Save log records fields values as dictionary and return
    log_record_parsed = {'date': splited_line[0].strip(), 
                         'time': splited_line[1].strip(), 
                         'level': splited_line[2].strip(), 
                         'message': splited_line[3].strip()}
    return log_record_parsed

# Define function to read log records from file. Define encoding explicitly as UTF-8 to avoid hidden issues
def load_logs(path: str, encoding='utf-8') -> list:
    # This function read file and return list of records, stripped of unnecessary characters
    # Function raises different exceptions if cannot read file correctly:
    # - OSError if file does not exist
    # - ValueError if file is empty or cannot be decoded

    # Try to read file line by line using context manager
    try:
        # Open file using with statement to ensure file always would be correctly closed
        with open(path, 'r', encoding=encoding) as fh:
            # Read file line by line
            raw_data = fh.readlines()
            
            # Strip unnecessary characters for each line
            records = [record.strip() for record in raw_data if record.strip()]
    
    # Raise error if file encoding is incompatible
    except UnicodeDecodeError as e:
        raise ValueError(f'Cannot decode file {path}, file encoding is not compatible with {encoding.upper()}') from e
    
    # Raise error for other causes (e.g., file does not exist)
    except OSError as e:
        raise OSError(f'Cannot read file from {path}, file is damaged or does not exist') from e

    # Raise error if file is empty
    if not records:
        raise ValueError(f'File {path} is empty')
    
    # Return read records
    return records

# Define function to filter log records by level
def filter_logs_by_level(logs: list, level: str) -> list:
    # Use filter() and lambda function to filter records in provided list (functional programming methods demonstration)
    filtered_log_records = list(filter(lambda x: x.get('level') == level, logs))
    return filtered_log_records

# Define function to count log records by level
def count_logs_by_level(logs: list) -> dict:
    # Use collections.Counter to calculate log records by level
    level_counts = Counter(log.get('level') for log in logs)
    # Convert from Counter to actual dictionary and return
    return {level: level_counts.get(level, 0) for level in LEVELS}

# Define function to display log count as a table
def display_log_counts(counts: dict) -> str:
    # Define table headers
    header1 = 'Log level'
    header2 = 'Quantity'

    # Define columns width
    col1_width = max(len(header1), *(len(str(k)) for k in counts.keys()))
    col2_width = max(len(header2), *(len(str(v)) for v in counts.values()))

    # Prepare a list for setting table lines
    lines = []
    # Add an empty string to visually separate from the command line prompt
    lines.append('')
    # Add header line
    lines.append(f'{header1:<{col1_width}} | {header2:<{col2_width}}')
    # Add header separator
    lines.append(f'{"-" * col1_width}-|-{"-" * col2_width}')

    # Add records to table, aligned with columns width
    for level, qty in counts.items():
        lines.append(f'{str(level):<{col1_width}} | {str(qty):<{col2_width}}')

    # Return prepared table as a single string
    return '\n'.join(lines)

def display_log_details(records: list, level: str) -> str:
    lines = []
    lines.append('')
    lines.append(f'Log level {level} details:')

    for item in records:
        lines.append(f'{item.get("date")} {item.get("time")} - {item.get("message")}')
    return '\n'.join(lines)

def main():
    # In this program, main() function handles command-line calls, functions calls and output. 
    # Application logic is contained in separate functions.
    
    # Check if user provided path to log file as an argument when launch program via CLI
    if len(sys.argv) < 2:
        raise ValueError('Run as python main.py <path_to_log_file> <log_level_(optional)>')
    
    # Assign path to log file from args
    log_file_path = sys.argv[1]

    # Call function to read records from log file
    log_lines = load_logs(log_file_path)

    # Call function to parse fields values from log records
    log_parsed_records = [parse_log_line(line) for line in log_lines]
    
    # Count log records number by log level and print to console
    log_level_count = count_logs_by_level(log_parsed_records)
    print(display_log_counts(log_level_count))

    # Check if user specified log level
    if len(sys.argv) >= 3:
        # Assign log level from args
        error_level = sys.argv[2].strip().upper()

        # Check if user provided correct log level
        if error_level not in LEVELS:
            raise ValueError(f'Invalid log level {error_level!r}. Use one of: {", ".join(LEVELS)}')

        # If user provided correct error level - filter records by level and print to console
        filtered_logs_records = filter_logs_by_level(log_parsed_records, error_level)
        print(display_log_details(filtered_logs_records, error_level))

# This code executes main() function if script is launched from command line
if __name__ == "__main__":
    main()