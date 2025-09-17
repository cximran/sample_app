import pandas as pd
import argparse
import os

def excel_to_csv(excel_file, output_dir):
    """
    Converts each sheet of an Excel file to a CSV file.

    Args:
        excel_file (str): The path to the input Excel file.
        output_dir (str): The path to the output directory.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    xls = pd.ExcelFile(excel_file)
    for sheet_name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name)
        csv_file_path = os.path.join(output_dir, f"{sheet_name}.csv")
        df.to_csv(csv_file_path, index=False)
        print(f"Successfully converted sheet '{sheet_name}' to '{csv_file_path}'")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert Excel sheets to CSV files.")
    parser.add_argument("excel_file", help="The path to the input Excel file.")
    parser.add_argument("output_dir", help="The path to the output directory for CSV files.")
    args = parser.parse_args()

    excel_to_csv(args.excel_file, args.output_dir)
