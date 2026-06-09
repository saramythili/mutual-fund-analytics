import pandas as pd
import os

RAW_FOLDER = "data/raw"
PROCESSED_FOLDER = "data/processed"

# Create processed folder if it doesn't exist
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

# Get all CSV files
csv_files = [f for f in os.listdir(RAW_FOLDER) if f.endswith(".csv")]

print(f"Found {len(csv_files)} CSV files")

for file in csv_files:

    print(f"\nProcessing {file}")

    file_path = os.path.join(RAW_FOLDER, file)

    try:
        df = pd.read_csv(file_path)

        # Remove duplicates
        df = df.drop_duplicates()

        # Clean column names
        df.columns = df.columns.str.strip()

        # Clean text columns
        for col in df.select_dtypes(include="object").columns:
            df[col] = df[col].astype(str).str.strip()

        output_path = os.path.join(PROCESSED_FOLDER, file)

        df.to_csv(output_path, index=False)

        print(f"Saved: {output_path}")

    except Exception as e:
        print(f"Error processing {file}: {e}")

print("\nData Cleaning Complete!")