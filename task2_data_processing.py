import os

import glob

import pandas as pd



# Task 2 - Clean the Data and Save as CSV

# This script loads the JSON file from Task 1,

# cleans the data, and saves it as a CSV file.





def find_latest_json_file():

  # Find all JSON files that match the Task 1 naming style

  files = glob.glob("data/trends_*.json")



  if not files:

    return None



  # Pick the most recently modified file

  latest_file = max(files, key=os.path.getmtime)

  return latest_file





def main():

  # Step 1: Find the input JSON file

  json_file = find_latest_json_file()



  if json_file is None:

    print("No JSON file found in data/ folder.")

    return



  # Step 2: Load JSON into a Pandas DataFrame

  try:

    df = pd.read_json(json_file)

  except Exception as e:

    print("Error reading JSON file:", e)

    return



  print(f"Loaded {len(df)} stories from {json_file}")



  # Step 3: Remove duplicate rows based on post_id

  df = df.drop_duplicates(subset="post_id")

  print(f"After removing duplicates: {len(df)}")



  # Step 4: Drop rows where post_id, title, or score is missing

  df = df.dropna(subset=["post_id", "title", "score"])

  print(f"After removing nulls: {len(df)}")



  # Step 5: Clean title by removing extra spaces

  df["title"] = df["title"].astype(str).str.strip()



  # Step 6: Convert score and num_comments into integers

  df["score"] = pd.to_numeric(df["score"], errors="coerce")

  df["num_comments"] = pd.to_numeric(df["num_comments"], errors="coerce")



  # If conversion created invalid values, fill comments with 0 and drop bad scores

  df["num_comments"] = df["num_comments"].fillna(0)

  df = df.dropna(subset=["score"])



  df["score"] = df["score"].astype(int)

  df["num_comments"] = df["num_comments"].astype(int)



  # Step 7: Remove low-quality rows where score is less than 5

  df = df[df["score"] >= 5]

  print(f"After removing low scores: {len(df)}")



  # Step 8: Save cleaned data as CSV

  output_file = "data/trends_clean.csv"

  df.to_csv(output_file, index=False)



  print(f"\nSaved {len(df)} rows to {output_file}")



  # Step 9: Print stories-per-category summary

  print("\nStories per category:")

  category_counts = df["category"].value_counts()



  for category, count in category_counts.items():

    print(f"{category:<15} {count}")





if __name__ == "__main__":

  main()