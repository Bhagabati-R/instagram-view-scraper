from apify_client import ApifyClient
import streamlit as st
from datetime import datetime, timedelta, UTC


def fetch_instagram_data(profile_url, days_limit):

    client = ApifyClient(st.secrets["APIFY_TOKEN"])
    run_input = {
        "addParentData": False,
        "directUrls": [profile_url],
        "resultsLimit": 100,
        "resultsType": "posts"
    }

    run = client.actor(
        "apify/instagram-scraper"
    ).call(run_input=run_input)

    dataset_id = run.default_dataset_id

    cutoff_date = (
        datetime.now(UTC).replace(tzinfo=None)
        - timedelta(days=days_limit)
    )

    data = []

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

    return data