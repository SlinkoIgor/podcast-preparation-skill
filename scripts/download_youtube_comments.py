#!/usr/bin/env python3
"""
Download YouTube comments from videos related to a topic.

Usage:
    python3 download_youtube_comments.py <topic> <video_urls_file> <output_file>

    video_urls_file: Text file with one YouTube URL per line
    output_file: JSON file to save comments
"""

import sys
import json
from typing import List, Dict
try:
    from youtube_comment_downloader import YoutubeCommentDownloader
except ImportError:
    print("Error: youtube-comment-downloader not installed.")
    print("Install with: pip3 install youtube-comment-downloader")
    sys.exit(1)


def download_comments_from_videos(video_urls: List[str]) -> List[Dict]:
    """Download comments from multiple YouTube videos."""
    downloader = YoutubeCommentDownloader()
    all_comments = []

    for url in video_urls:
        url = url.strip()
        if not url:
            continue

        print(f"Downloading comments from: {url}")
        try:
            comments = downloader.get_comments_from_url(url, sort_by=1)  # sort_by=1 means "Top comments"
            video_comments = []

            for comment in comments:
                video_comments.append({
                    'text': comment.get('text', ''),
                    'votes': comment.get('votes', 0),
                    'author': comment.get('author', ''),
                    'time': comment.get('time', ''),
                    'video_url': url
                })

            all_comments.extend(video_comments)
            print(f"  Downloaded {len(video_comments)} comments")

        except Exception as e:
            print(f"  Error downloading from {url}: {e}")
            continue

    return all_comments


def main():
    if len(sys.argv) != 4:
        print("Usage: python3 download_youtube_comments.py <topic> <video_urls_file> <output_file>")
        sys.exit(1)

    topic = sys.argv[1]
    urls_file = sys.argv[2]
    output_file = sys.argv[3]

    # Read video URLs
    try:
        with open(urls_file, 'r') as f:
            video_urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File {urls_file} not found")
        sys.exit(1)

    print(f"Downloading comments for topic: {topic}")
    print(f"Videos to process: {len(video_urls)}")

    # Download comments
    comments = download_comments_from_videos(video_urls)

    # Save to JSON
    output_data = {
        'topic': topic,
        'total_comments': len(comments),
        'comments': comments
    }

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"\nTotal comments downloaded: {len(comments)}")
    print(f"Saved to: {output_file}")


if __name__ == '__main__':
    main()
