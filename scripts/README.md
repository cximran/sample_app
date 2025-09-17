# Excel to CSV Converter

This script converts each sheet of an Excel spreadsheet to a separate CSV file.

## Prerequisites

Before running the script, you need to install the required Python libraries.

```bash
pip install -r requirements.txt
```

## Usage

To use the script, run the following command in your terminal:

```bash
python excel_to_csv.py <path_to_excel_file> <output_directory>
```

### Arguments

-   `<path_to_excel_file>`: The path to the input Excel file you want to convert.
-   `<output_directory>`: The directory where the CSV files will be saved.

### Example

```bash
python excel_to_csv.py my_spreadsheet.xlsx converted_csvs
```

This command will read the `my_spreadsheet.xlsx` file and create a new directory named `converted_csvs`. Inside this directory, you will find a CSV file for each sheet in the original Excel file.
