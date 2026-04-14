import os

import pandas as pd

import matplotlib.pyplot as plt



# Task 4 - Visualizations

# This script loads the analysed CSV from Task 3

# and creates 3 charts + 1 bonus dashboard.





def shorten_title(title, max_len=50):

  # shorten long titles for the horizontal bar chart

  if len(title) > max_len:

    return title[:max_len] + "..."

  return title





def main():

  input_file = "data/trends_analysed.csv"

  output_folder = "outputs"



  # create outputs folder if it does not exist

  os.makedirs(output_folder, exist_ok=True)



  # load the CSV

  df = pd.read_csv(input_file)



  # -----------------------------

  # Chart 1: Top 10 stories by score

  # -----------------------------

  top_10 = df.sort_values("score", ascending=False).head(10).copy()

  top_10["short_title"] = top_10["title"].apply(shorten_title)



  plt.figure(figsize=(10, 6))

  plt.barh(top_10["short_title"], top_10["score"], color="skyblue")

  plt.xlabel("Score")

  plt.ylabel("Story Title")

  plt.title("Top 10 Stories by Score")

  plt.gca().invert_yaxis()

  plt.tight_layout()

  plt.savefig("outputs/chart1_top_stories.png")

  plt.close()



  # -----------------------------

  # Chart 2: Stories per category

  # -----------------------------

  category_counts = df["category"].value_counts()



  plt.figure(figsize=(8, 5))

  plt.bar(category_counts.index, category_counts.values,

      color=["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f"])

  plt.xlabel("Category")

  plt.ylabel("Number of Stories")

  plt.title("Stories per Category")

  plt.tight_layout()

  plt.savefig("outputs/chart2_categories.png")

  plt.close()



  # -----------------------------

  # Chart 3: Score vs Comments

  # -----------------------------

  colors = df["is_popular"].map({True: "green", False: "red"})



  plt.figure(figsize=(8, 5))

  plt.scatter(df["score"], df["num_comments"], c=colors, alpha=0.7)

  plt.xlabel("Score")

  plt.ylabel("Number of Comments")

  plt.title("Score vs Comments")

  plt.tight_layout()

  plt.savefig("outputs/chart3_scatter.png")

  plt.close()



  # -----------------------------

  # Bonus Dashboard

  # -----------------------------

  fig, axes = plt.subplots(2, 2, figsize=(14, 10))

  fig.suptitle("TrendPulse Dashboard", fontsize=16)



  # chart 1 in dashboard

  axes[0, 0].barh(top_10["short_title"], top_10["score"], color="skyblue")

  axes[0, 0].set_title("Top 10 Stories by Score")

  axes[0, 0].set_xlabel("Score")

  axes[0, 0].set_ylabel("Story Title")

  axes[0, 0].invert_yaxis()



  # chart 2 in dashboard

  axes[0, 1].bar(category_counts.index, category_counts.values,

          color=["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f"])

  axes[0, 1].set_title("Stories per Category")

  axes[0, 1].set_xlabel("Category")

  axes[0, 1].set_ylabel("Count")



  # chart 3 in dashboard

  axes[1, 0].scatter(df["score"], df["num_comments"], c=colors, alpha=0.7)

  axes[1, 0].set_title("Score vs Comments")

  axes[1, 0].set_xlabel("Score")

  axes[1, 0].set_ylabel("Comments")



  # leave the 4th subplot empty or use it as text summary

  axes[1, 1].axis("off")

  axes[1, 1].text(

    0.1, 0.7,

    f"Total stories: {len(df)}\n"

    f"Categories: {df['category'].nunique()}\n"

    f"Popular stories: {df['is_popular'].sum()}",

    fontsize=12

  )



  plt.tight_layout()

  plt.savefig("outputs/dashboard.png")

  plt.close()



  print("Saved all charts to outputs/")





if __name__ == "__main__":

  main()