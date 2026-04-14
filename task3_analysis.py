import os

import pandas as pd

import numpy as np



# Task 3 - Analysis with Pandas and NumPy

# This script loads the cleaned CSV from Task 2,

# explores the data, performs analysis, adds new columns,

# and saves the updated file for Task 4.





def main():

  input_file = "data/trends_clean.csv"

  output_file = "data/trends_analysed.csv"



  # check if the input file exists

  if not os.path.exists(input_file):

    print(f"File not found: {input_file}")

    return



  # load the CSV into a DataFrame

  df = pd.read_csv(input_file)



  # print shape of the data

  print(f"Loaded data: {df.shape}")



  # print first 5 rows

  print("\nFirst 5 rows:")

  print(df.head())



  # average values across all stories

  avg_score = df["score"].mean()

  avg_comments = df["num_comments"].mean()



  print(f"\nAverage score : {avg_score:,.0f}")

  print(f"Average comments: {avg_comments:,.0f}")



  # convert columns to NumPy arrays for analysis

  scores = df["score"].to_numpy()

  comments = df["num_comments"].to_numpy()



  # NumPy statistics

  mean_score = np.mean(scores)

  median_score = np.median(scores)

  std_score = np.std(scores)

  max_score = np.max(scores)

  min_score = np.min(scores)



  print("\n--- NumPy Stats ---")

  print(f"Mean score : {mean_score:,.0f}")

  print(f"Median score: {median_score:,.0f}")

  print(f"Std deviation: {std_score:,.0f}")

  print(f"Max score  : {max_score:,.0f}")

  print(f"Min score  : {min_score:,.0f}")



  # category with the most stories

  top_category = df["category"].value_counts().idxmax()

  top_category_count = df["category"].value_counts().max()



  print(f"\nMost stories in: {top_category} ({top_category_count} stories)")



  # story with the most comments

  most_commented_row = df.loc[df["num_comments"].idxmax()]

  print(

    f'\nMost commented story: "{most_commented_row["title"]}" - '

    f'{most_commented_row["num_comments"]:,} comments'

  )



  # add new columns

  df["engagement"] = df["num_comments"] / (df["score"] + 1)

  df["is_popular"] = df["score"] > avg_score



  # save updated data

  df.to_csv(output_file, index=False)

  print(f"\nSaved to {output_file}")





if __name__ == "__main__":

  main()