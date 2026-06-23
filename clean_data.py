import pandas as pd
import os

raw_path = "data/raw"
processed_path = "data/processed"

os.makedirs(processed_path, exist_ok=True)

for file in os.listdir(raw_path):

    if file.endswith(".csv"):

        print(f"Cleaning {file}")

        df = pd.read_csv(os.path.join(raw_path, file))

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Remove fully empty rows
        df = df.dropna(how="all")

        output_file = os.path.join(processed_path, file)

        df.to_csv(output_file, index=False)

print("All files cleaned successfully!")