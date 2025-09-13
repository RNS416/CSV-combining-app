import os
import pandas as pd
import glob
import csv

def find_header_line(file_path):
    """
    Detect the first line that looks like a proper CSV header.
    We'll consider it a header if it has at least 2 comma-separated fields.
    """
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for i, line in enumerate(f):
            if line.count(',') >= 1:
                return i
    return 0  # Default to first line if no commas found

def main():
    FOLDER_PATH = os.getcwd()
    OUTPUT_FILE = os.path.join(FOLDER_PATH, 'combined_output.csv')

    failed_files = []
    combined_dataframes = []

    csv_files = glob.glob(os.path.join(FOLDER_PATH, '*.csv'))

    print(f"\n📄 Found {len(csv_files)} CSV files to process.\n")

    for index, file_path in enumerate(csv_files, start=1):
        file_name = os.path.basename(file_path)
        try:
            print(f"[{index}/{len(csv_files)}] Reading: {file_name}")
            header_line = find_header_line(file_path)
            df = pd.read_csv(file_path, skiprows=header_line, on_bad_lines='skip', dtype=str, encoding='utf-8', engine='python')
            df.columns = [col.strip() for col in df.columns]
            if not df.empty:
                combined_dataframes.append(df)
            else:
                print(f"⚠️ No data found in: {file_name}")
        except Exception as e:
            print(f"❌ Failed to read {file_name}: {e}")
            failed_files.append(file_name)

    if combined_dataframes:
        try:
            combined_df = pd.concat(combined_dataframes, ignore_index=True, sort=False)
            combined_df.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
            print(f"\n✅ Combined CSV saved to:\n{OUTPUT_FILE}")
        except Exception as e:
            print(f"❌ Error saving combined file: {e}")
    else:
        print("\n⚠️ No valid CSV files were processed.")

    if failed_files:
        print("\n⚠️ The following files failed to read:")
        for f in failed_files:
            print(f" - {f}")

    input("\n✅ Done. Press Enter to exit.")

if __name__ == "__main__":
    main()
