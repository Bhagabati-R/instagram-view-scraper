from apify_client import ApifyClient
from config import API_TOKEN
import pandas as pd
from datetime import datetime, timedelta, UTC

# -----------------------------
# USER INPUT
# -----------------------------
profile_url = input("Enter Instagram Profile URL: ")
days_limit = int(input("Enter number of days: "))

# -----------------------------
# APIFY CLIENT
# -----------------------------
client = ApifyClient(API_TOKEN)

run_input = {
    "addParentData": False,
    "directUrls": [profile_url],
    "resultsLimit": 100,
    "resultsType": "posts"
}

print("\nFetching Instagram posts...\n")

run = client.actor("apify/instagram-scraper").call(run_input=run_input)

dataset_id = run.default_dataset_id

# cutoff date
cutoff_date = datetime.now(UTC).replace(tzinfo=None) - timedelta(days=days_limit)

data = []

# -----------------------------
# SCRAPING DATA
# -----------------------------
for item in client.dataset(dataset_id).iterate_items():

    timestamp = item.get("timestamp")

    if not timestamp:
        continue

    try:
        post_date = datetime.fromisoformat(
            timestamp.replace("Z", "+00:00")
        ).replace(tzinfo=None)

    except Exception:
        continue

    if post_date < cutoff_date:
        continue

    data.append({
        "Post URL": item.get("url"),
        "Date Posted": timestamp,
        "Comments": item.get("commentsCount"),
        "Views": item.get("videoViewCount"),
        "Play Count": item.get("videoPlayCount"),
        "Likes": item.get("likesCount")
    })

# -----------------------------
# SAVE EXCEL (FIXED)
# -----------------------------
df = pd.DataFrame(data)

filename = f"instagram_silonium_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
df.to_excel(filename, index=False)

# -----------------------------
# RESULT
# -----------------------------
print("\n=================================")
print("Total Posts Found:", len(df))
print("Excel Saved Successfully")
print("File:", filename)
print("=================================")