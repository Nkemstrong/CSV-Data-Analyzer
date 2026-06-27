
"""
CSV Data Analyzer — B8_Mini Project
Reads a CSV file and prints statistical summaries for each column.
"""
# Program description (docstring)


import csv
# Imports CSV module for reading CSV files

import sys
# Used to read command-line arguments

from pathlib import Path
# Used for safe file path handling


def read_csv(filename):
    """Read CSV and return list of dictionaries."""

    path = Path(filename)
    # Convert filename into a Path object

    if not path.exists():
        # Check if file exists
        raise FileNotFoundError
        # Stop program if file is missing

    with open(filename, "r", encoding="utf-8") as file:
        # Open file safely in read mode

        reader = csv.DictReader(file)
        # Read CSV as dictionary (column-based format)

        data = list(reader)
        # Convert reader object to list of rows

        if not data:
            # Check if file has no data
            raise ValueError("CSV file is empty")
            # Stop program if empty file

        return data
        # Return CSV data


def detect_numeric(data):
    """Find numeric columns."""

    numeric_columns = []
    # List to store numeric column names          

    for column in data[0].keys():
        # Loop through all column names         

        is_numeric = True
        # Assume column is numeric initially          

        for row in data:
            # Loop through each row

            value = row[column]
            # Get value from column

            try:
                float(value)
                # Try converting value to float
            except ValueError:
                is_numeric = False
                # If conversion fails, it's not numeric
                break
                # Stop checking this column

        if is_numeric:
            numeric_columns.append(column)
            # Add column to numeric list if valid

    return numeric_columns
    # Return list of numeric columns


def calculate_stats(values):
    """Calculate statistics for numeric values."""

    values = [float(v) for v in values]
    # Convert all values to float

    return {
        "count": len(values),
        # Total number of values

        "sum": sum(values),
        # Total sum of values

        "mean": sum(values) / len(values),             
        # Average value

        "min": min(values),
        # Smallest value

        "max": max(values)
        # Largest value
    }
    # Return statistics dictionary


def format_report(data, filename):
    """Print formatted analysis report."""

    print("\n" + "=" * 60)
    # Print top separator

    print("CSV ANALYSIS REPORT")
    # Print title

    print("=" * 60)
    # Print separator line

    print(f"File: {filename}")
    # Show filename

    print(f"Total rows: {len(data)}")
    # Show number of rows

    print(f"Total columns: {len(data[0].keys())}")
    # Show number of columns

    numeric_cols = detect_numeric(data)
    # Get numeric columns

    print("\nNUMERIC COLUMNS:")
    # Section header

    print("-" * 60)
    # Separator line

    for col in numeric_cols:
        # Loop through numeric columns

        values = [row[col] for row in data]
        # Get all values in column

        stats = calculate_stats(values)
        # Calculate statistics

        print(f"\nColumn: {col}")
        # Print column name

        print(f"Count  : {stats['count']}")
        # Print count

        print(f"Sum    : {stats['sum']:.2f}")
        # Print sum (2 decimal places)

        print(f"Mean   : {stats['mean']:.2f}")
        # Print mean (2 decimal places)

        print(f"Min    : {stats['min']:.2f}")
        # Print minimum

        print(f"Max    : {stats['max']:.2f}")
        # Print maximum

    print("\nNON-NUMERIC COLUMNS:")
    # Section header

    print("-" * 60)
    # Separator line

    for col in data[0].keys():
        # Loop through all columns

        if col not in numeric_cols:
            # Check if column is non-numeric

            values = [row[col] for row in data]
            # Get all values

            unique_values = len(set(values))
            # Count unique values

            print(f"Column: {col} → {len(values)} values, {unique_values} unique")
            # Print summary


def main():
    """Main function to run program."""

    if len(sys.argv) > 1:
        # Check if filename is provided in terminal

        filename = sys.argv[1]
        # Use command-line filename

    else:
        # If not provided

        filename = input("Enter CSV filename: ").strip()
        # Ask user for filename and remove spaces

    try:
        data = read_csv(filename)
        # Read CSV file

        format_report(data, filename)
        # Print report

    except FileNotFoundError:
        # Handle missing file error

        print(f"Error: File '{filename}' not found.")
        # Show error message

        sys.exit(1)
        # Stop program

    except ValueError as e:
        # Handle empty file error

        print(f"Error: {e}")
        # Print error message

        sys.exit(1)
        # Stop program


if __name__ == "__main__":
    # Check if script is being run directly

    main()
    # Run main function