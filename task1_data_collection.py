import requests

import json

import os

import time

from datetime import datetime



# API links

top_stories_url = "https://hacker-news.firebaseio.com/v0/topstories.json"

item_url = "https://hacker-news.firebaseio.com/v0/item/{}.json"



# header given in the question

headers = {"User-Agent": "TrendPulse/1.0"}



# category keywords

keywords = {

  "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],

  "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],

  "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],

  "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],

  "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]

}





def get_data(url):

  try:

    response = requests.get(url, headers=headers, timeout=10)

    response.raise_for_status()

    return response.json()

  except requests.RequestException as e:

    print("Request failed:", e)

    return None





def find_category(title):

  title = title.lower()



  for category, words in keywords.items():

    for word in words:

      if word.lower() in title:

        return category



  return None





def main():

  # create folder if not present

  if not os.path.exists("data"):

    os.makedirs("data")



  story_ids = get_data(top_stories_url)

  if not story_ids:

    print("Could not fetch top stories.")

    return



  story_ids = story_ids[:500]



  final_stories = []

  count_per_category = {

    "technology": 0,

    "worldnews": 0,

    "sports": 0,

    "science": 0,

    "entertainment": 0

  }



  total_categories = list(count_per_category.keys())



  for i, category_name in enumerate(total_categories):

    for story_id in story_ids:

      if count_per_category[category_name] >= 25:

        break



      story = get_data(item_url.format(story_id))

      if not story:

        continue



      if story.get("type") != "story":

        continue



      title = story.get("title", "")

      if title == "":

        continue



      matched_category = find_category(title)



      if matched_category == category_name:

        story_data = {

          "post_id": story.get("id"),

          "title": story.get("title", ""),

          "category": matched_category,

          "score": story.get("score", 0),

          "num_comments": story.get("descendants", 0),

          "author": story.get("by", ""),

          "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        }



        final_stories.append(story_data)

        count_per_category[category_name] += 1



    # sleep once after each category loop

    if i < len(total_categories) - 1:

      time.sleep(2)



  today = datetime.now().strftime("%Y%m%d")

  file_name = f"data/trends_{today}.json"



  with open(file_name, "w", encoding="utf-8") as f:

    json.dump(final_stories, f, indent=2)



  print(f"Collected {len(final_stories)} stories. Saved to {file_name}")





if __name__ == "__main__":

  main()