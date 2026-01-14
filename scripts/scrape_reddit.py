#!/usr/bin/env python3
"""
Scrape Reddit posts and comments for a given topic.

Usage:
    python3 scrape_reddit.py <topic> <subreddits_file> <output_file> [--months=12]

    subreddits_file: Text file with one subreddit name per line (without r/)
    output_file: JSON file to save posts and comments
    --months: Number of months to look back (default: 12)
"""

import sys
import json
import requests
import time
from datetime import datetime, timedelta
from typing import List, Dict
from urllib.parse import quote


def search_reddit_posts(topic: str, subreddit: str, months_back: int = 12) -> List[Dict]:
    """
    Search Reddit posts using the JSON API (no authentication required for reading).
    """
    posts = []
    cutoff_date = datetime.now() - timedelta(days=months_back * 30)
    cutoff_timestamp = int(cutoff_date.timestamp())

    # Use Reddit's JSON API
    search_url = f"https://www.reddit.com/r/{subreddit}/search.json"
    params = {
        'q': topic,
        'restrict_sr': 'on',
        'sort': 'relevance',
        'limit': 100,
        't': 'year'  # time filter
    }

    headers = {
        'User-Agent': 'Mozilla/5.0 (compatible; PodlodkaBot/1.0)'
    }

    try:
        print(f"  Searching r/{subreddit}...")
        response = requests.get(search_url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()

        for post in data.get('data', {}).get('children', []):
            post_data = post.get('data', {})
            created_utc = post_data.get('created_utc', 0)

            # Filter by date
            if created_utc < cutoff_timestamp:
                continue

            posts.append({
                'title': post_data.get('title', ''),
                'selftext': post_data.get('selftext', ''),
                'url': f"https://www.reddit.com{post_data.get('permalink', '')}",
                'score': post_data.get('score', 0),
                'num_comments': post_data.get('num_comments', 0),
                'created_utc': created_utc,
                'created_date': datetime.fromtimestamp(created_utc).strftime('%Y-%m-%d'),
                'subreddit': subreddit,
                'author': post_data.get('author', '[deleted]'),
            })

        time.sleep(2)  # Rate limiting

    except requests.exceptions.RequestException as e:
        print(f"    Error: {e}")

    return posts


def get_hot_posts_from_subreddit(subreddit: str, months_back: int = 12) -> List[Dict]:
    """
    Get hot/top posts from a subreddit.
    """
    posts = []
    cutoff_date = datetime.now() - timedelta(days=months_back * 30)
    cutoff_timestamp = int(cutoff_date.timestamp())

    url = f"https://www.reddit.com/r/{subreddit}/top.json"
    params = {
        'limit': 100,
        't': 'year'  # top posts from the past year
    }

    headers = {
        'User-Agent': 'Mozilla/5.0 (compatible; PodlodkaBot/1.0)'
    }

    try:
        print(f"  Getting top posts from r/{subreddit}...")
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()

        for post in data.get('data', {}).get('children', []):
            post_data = post.get('data', {})
            created_utc = post_data.get('created_utc', 0)

            if created_utc < cutoff_timestamp:
                continue

            posts.append({
                'title': post_data.get('title', ''),
                'selftext': post_data.get('selftext', ''),
                'url': f"https://www.reddit.com{post_data.get('permalink', '')}",
                'score': post_data.get('score', 0),
                'num_comments': post_data.get('num_comments', 0),
                'created_utc': created_utc,
                'created_date': datetime.fromtimestamp(created_utc).strftime('%Y-%m-%d'),
                'subreddit': subreddit,
                'author': post_data.get('author', '[deleted]'),
            })

        time.sleep(2)  # Rate limiting

    except requests.exceptions.RequestException as e:
        print(f"    Error: {e}")

    return posts


def main():
    if len(sys.argv) < 4:
        print("Usage: python3 scrape_reddit.py <topic> <subreddits_file> <output_file> [--months=12]")
        sys.exit(1)

    topic = sys.argv[1]
    subreddits_file = sys.argv[2]
    output_file = sys.argv[3]
    months_back = 12

    # Parse optional months argument
    for arg in sys.argv[4:]:
        if arg.startswith('--months='):
            months_back = int(arg.split('=')[1])

    # Read subreddits
    try:
        with open(subreddits_file, 'r') as f:
            subreddits = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File {subreddits_file} not found")
        sys.exit(1)

    print(f"Scraping Reddit for topic: {topic}")
    print(f"Subreddits to process: {len(subreddits)}")
    print(f"Looking back: {months_back} months\n")

    all_posts = []

    for subreddit in subreddits:
        # Search for topic
        search_posts = search_reddit_posts(topic, subreddit, months_back)
        all_posts.extend(search_posts)

        # Get hot/top posts
        hot_posts = get_hot_posts_from_subreddit(subreddit, months_back)
        all_posts.extend(hot_posts)

    # Remove duplicates based on URL
    unique_posts = {post['url']: post for post in all_posts}.values()
    all_posts = sorted(unique_posts, key=lambda x: x['score'], reverse=True)

    # Save to JSON
    output_data = {
        'topic': topic,
        'months_back': months_back,
        'subreddits': subreddits,
        'total_posts': len(all_posts),
        'posts': all_posts
    }

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"\nTotal posts collected: {len(all_posts)}")
    print(f"Saved to: {output_file}")


if __name__ == '__main__':
    main()
