#!/usr/bin/env python3
"""
Search Podlodka transcripts for mentions of a topic.

Usage:
    python3 search_past_episodes.py <topic> <output_file> [--keywords="keyword1,keyword2"]

Searches the Podlodka transcripts repository for mentions of the topic
and extracts the most relevant episodes.
"""

import sys
import json
import requests
import re
from typing import List, Dict, Tuple
from collections import defaultdict


def get_transcript_files() -> List[Dict]:
    """
    Fetch list of transcript files from GitHub repo using API.
    """
    api_url = "https://api.github.com/repos/PodlodkaCrew/transcripts/contents"
    headers = {
        'Accept': 'application/vnd.github.v3+json',
        'User-Agent': 'PodlodkaBot/1.0'
    }

    try:
        response = requests.get(api_url, headers=headers, timeout=10)
        response.raise_for_status()
        files = response.json()

        # Filter for markdown files
        transcript_files = [
            f for f in files
            if f.get('name', '').endswith('.md') and f.get('type') == 'file'
        ]

        return transcript_files
    except requests.exceptions.RequestException as e:
        print(f"Error fetching transcript list: {e}")
        return []


def download_transcript(file_url: str) -> str:
    """
    Download transcript content from GitHub.
    """
    headers = {
        'Accept': 'application/vnd.github.v3.raw',
        'User-Agent': 'PodlodkaBot/1.0'
    }

    try:
        response = requests.get(file_url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error downloading transcript: {e}")
        return ""


def extract_episode_title(filename: str, content: str) -> str:
    """
    Extract episode title from filename or content.
    """
    # Try to extract from first line (usually # Title)
    lines = content.split('\n')
    for line in lines[:10]:
        if line.startswith('#'):
            title = line.lstrip('#').strip()
            if title:
                return title

    # Fallback to filename
    return filename.replace('.md', '').replace('_', ' ').replace('-', ' ')


def search_transcript(content: str, keywords: List[str]) -> Tuple[int, List[str]]:
    """
    Search transcript for keywords and extract relevant snippets.
    Returns (match_count, snippets)
    """
    content_lower = content.lower()
    matches = 0
    snippets = []

    # Split into sentences/paragraphs
    paragraphs = re.split(r'\n\n+', content)

    for keyword in keywords:
        keyword_lower = keyword.lower()
        matches += content_lower.count(keyword_lower)

        # Find paragraphs containing the keyword
        for para in paragraphs:
            if keyword_lower in para.lower() and len(para) > 20:
                # Clean up the snippet
                snippet = para.strip()
                # Remove markdown headers
                snippet = re.sub(r'^#+\s*', '', snippet)
                # Limit length
                if len(snippet) > 300:
                    snippet = snippet[:300] + "..."

                if snippet and snippet not in snippets:
                    snippets.append(snippet)

                # Only keep top 3 snippets per transcript
                if len(snippets) >= 3:
                    break

        if len(snippets) >= 3:
            break

    return matches, snippets


def search_past_episodes(topic: str, additional_keywords: List[str] = None) -> List[Dict]:
    """
    Search all transcripts for mentions of the topic.
    """
    print(f"Searching Podlodka transcripts for: {topic}")

    # Prepare keywords
    keywords = [topic]
    if additional_keywords:
        keywords.extend(additional_keywords)

    print(f"Keywords: {', '.join(keywords)}")

    # Get list of transcript files
    print("\nFetching transcript list...")
    transcript_files = get_transcript_files()
    print(f"Found {len(transcript_files)} transcript files")

    results = []

    print("\nSearching transcripts...")
    for idx, file_info in enumerate(transcript_files, 1):
        filename = file_info.get('name', '')
        file_url = file_info.get('download_url', '')

        print(f"  [{idx}/{len(transcript_files)}] {filename}", end='')

        # Download transcript
        content = download_transcript(file_url)
        if not content:
            print(" - SKIP")
            continue

        # Extract title
        title = extract_episode_title(filename, content)

        # Search for keywords
        match_count, snippets = search_transcript(content, keywords)

        if match_count > 0:
            print(f" - {match_count} matches")
            results.append({
                'title': title,
                'filename': filename,
                'match_count': match_count,
                'snippets': snippets,
                'url': f"https://github.com/PodlodkaCrew/transcripts/blob/master/{filename}"
            })
        else:
            print(" - no matches")

    # Sort by match count
    results.sort(key=lambda x: x['match_count'], reverse=True)

    return results


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    topic = sys.argv[1]
    output_file = sys.argv[2]

    # Parse additional keywords if provided
    additional_keywords = []
    for arg in sys.argv[3:]:
        if arg.startswith('--keywords='):
            keywords_str = arg.split('=', 1)[1]
            additional_keywords = [k.strip() for k in keywords_str.split(',')]

    # Search transcripts
    results = search_past_episodes(topic, additional_keywords)

    # Save results
    output_data = {
        'topic': topic,
        'keywords': [topic] + additional_keywords,
        'total_episodes_searched': len(results),
        'episodes_with_matches': len([r for r in results if r['match_count'] > 0]),
        'top_episodes': results[:10]  # Save top 10
    }

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

    print(f"\n✓ Results saved to {output_file}")
    print(f"\nTop 3 episodes:")
    for i, episode in enumerate(results[:3], 1):
        print(f"\n{i}. {episode['title']}")
        print(f"   Matches: {episode['match_count']}")
        print(f"   URL: {episode['url']}")
        if episode['snippets']:
            print(f"   Sample: {episode['snippets'][0][:100]}...")


if __name__ == '__main__':
    main()
