#!/usr/bin/env python3
"""
Analyze collected YouTube and Reddit data to extract insights.

Usage:
    python3 analyze_data.py <youtube_json> <reddit_json> <output_file>
"""

import sys
import json
import re
from collections import Counter, defaultdict
from typing import List, Dict, Set


def extract_questions(text: str) -> List[str]:
    """Extract questions from text."""
    # Split by sentence endings
    sentences = re.split(r'[.!?]+', text)
    questions = [s.strip() for s in sentences if '?' in s or any(
        s.strip().lower().startswith(q) for q in ['what', 'why', 'how', 'when', 'where', 'who', 'is', 'are', 'can', 'should', 'would', 'could', 'does', 'do']
    )]
    return [q for q in questions if len(q) > 10]


def extract_keywords(text: str, min_length: int = 3) -> List[str]:
    """Extract potential keywords from text."""
    # Remove special characters and split
    words = re.findall(r'\b[a-zA-Z]{' + str(min_length) + r',}\b', text.lower())
    # Filter out common words
    stopwords = {'the', 'and', 'for', 'with', 'this', 'that', 'from', 'have', 'what', 'when',
                 'where', 'why', 'how', 'are', 'was', 'were', 'been', 'being', 'but', 'not',
                 'you', 'your', 'they', 'their', 'there', 'would', 'could', 'should', 'can',
                 'will', 'just', 'about', 'all', 'also', 'any', 'some', 'has', 'had'}
    return [w for w in words if w not in stopwords]


def analyze_youtube_comments(data: Dict) -> Dict:
    """Analyze YouTube comments."""
    comments = data.get('comments', [])

    # Sort by votes
    top_comments = sorted(comments, key=lambda x: x.get('votes', 0), reverse=True)[:50]

    # Extract questions
    all_questions = []
    for comment in comments:
        questions = extract_questions(comment.get('text', ''))
        for q in questions:
            all_questions.append({
                'question': q,
                'votes': comment.get('votes', 0),
                'source': 'youtube',
                'url': comment.get('video_url', '')
            })

    # Extract keywords
    all_text = ' '.join([c.get('text', '') for c in comments])
    keywords = extract_keywords(all_text)
    keyword_counts = Counter(keywords).most_common(50)

    return {
        'total_comments': len(comments),
        'top_comments': [{'text': c.get('text', ''), 'votes': c.get('votes', 0)} for c in top_comments[:20]],
        'questions': sorted(all_questions, key=lambda x: x['votes'], reverse=True)[:30],
        'top_keywords': [{'keyword': k, 'count': c} for k, c in keyword_counts]
    }


def analyze_reddit_posts(data: Dict) -> Dict:
    """Analyze Reddit posts."""
    posts = data.get('posts', [])

    # Sort by score
    top_posts = sorted(posts, key=lambda x: x.get('score', 0), reverse=True)[:50]

    # Group by date to find trending periods
    posts_by_month = defaultdict(list)
    for post in posts:
        month = post.get('created_date', '')[:7]  # YYYY-MM
        posts_by_month[month].append(post)

    # Extract questions from titles and text
    all_questions = []
    for post in posts:
        title_questions = extract_questions(post.get('title', ''))
        text_questions = extract_questions(post.get('selftext', ''))
        for q in title_questions + text_questions:
            all_questions.append({
                'question': q,
                'score': post.get('score', 0),
                'num_comments': post.get('num_comments', 0),
                'source': 'reddit',
                'url': post.get('url', ''),
                'subreddit': post.get('subreddit', '')
            })

    # Extract keywords
    all_text = ' '.join([p.get('title', '') + ' ' + p.get('selftext', '') for p in posts])
    keywords = extract_keywords(all_text)
    keyword_counts = Counter(keywords).most_common(50)

    # Find hot topics (posts with most engagement)
    hot_topics = []
    for post in top_posts[:20]:
        hot_topics.append({
            'title': post.get('title', ''),
            'score': post.get('score', 0),
            'num_comments': post.get('num_comments', 0),
            'url': post.get('url', ''),
            'date': post.get('created_date', ''),
            'subreddit': post.get('subreddit', '')
        })

    return {
        'total_posts': len(posts),
        'hot_topics': hot_topics,
        'questions': sorted(all_questions, key=lambda x: (x['score'] + x['num_comments']), reverse=True)[:30],
        'top_keywords': [{'keyword': k, 'count': c} for k, c in keyword_counts],
        'activity_by_month': {month: len(posts_list) for month, posts_list in sorted(posts_by_month.items())}
    }


def combine_insights(youtube_analysis: Dict, reddit_analysis: Dict) -> Dict:
    """Combine insights from both sources."""
    # Merge questions
    all_questions = youtube_analysis.get('questions', []) + reddit_analysis.get('questions', [])

    # Merge keywords
    youtube_kw = {item['keyword']: item['count'] for item in youtube_analysis.get('top_keywords', [])}
    reddit_kw = {item['keyword']: item['count'] for item in reddit_analysis.get('top_keywords', [])}
    all_keywords = {}
    for kw in set(list(youtube_kw.keys()) + list(reddit_kw.keys())):
        all_keywords[kw] = youtube_kw.get(kw, 0) + reddit_kw.get(kw, 0)

    top_combined_keywords = sorted(all_keywords.items(), key=lambda x: x[1], reverse=True)[:50]

    return {
        'youtube_summary': {
            'total_comments': youtube_analysis.get('total_comments', 0),
            'top_keywords': youtube_analysis.get('top_keywords', [])[:10]
        },
        'reddit_summary': {
            'total_posts': reddit_analysis.get('total_posts', 0),
            'top_keywords': reddit_analysis.get('top_keywords', [])[:10],
            'activity_by_month': reddit_analysis.get('activity_by_month', {})
        },
        'combined_keywords': [{'keyword': k, 'count': c} for k, c in top_combined_keywords],
        'all_questions': all_questions,
        'youtube_top_comments': youtube_analysis.get('top_comments', [])[:10],
        'reddit_hot_topics': reddit_analysis.get('hot_topics', [])[:10]
    }


def main():
    if len(sys.argv) != 4:
        print("Usage: python3 analyze_data.py <youtube_json> <reddit_json> <output_file>")
        sys.exit(1)

    youtube_file = sys.argv[1]
    reddit_file = sys.argv[2]
    output_file = sys.argv[3]

    # Load data
    try:
        with open(youtube_file, 'r', encoding='utf-8') as f:
            youtube_data = json.load(f)
    except FileNotFoundError:
        print(f"Warning: YouTube file {youtube_file} not found, using empty data")
        youtube_data = {'comments': []}

    try:
        with open(reddit_file, 'r', encoding='utf-8') as f:
            reddit_data = json.load(f)
    except FileNotFoundError:
        print(f"Warning: Reddit file {reddit_file} not found, using empty data")
        reddit_data = {'posts': []}

    print("Analyzing YouTube comments...")
    youtube_analysis = analyze_youtube_comments(youtube_data)

    print("Analyzing Reddit posts...")
    reddit_analysis = analyze_reddit_posts(reddit_data)

    print("Combining insights...")
    combined_insights = combine_insights(youtube_analysis, reddit_analysis)

    # Save to JSON
    output_data = {
        'youtube_analysis': youtube_analysis,
        'reddit_analysis': reddit_analysis,
        'combined_insights': combined_insights
    }

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"\nAnalysis complete!")
    print(f"Total questions extracted: {len(combined_insights['all_questions'])}")
    print(f"Top keywords identified: {len(combined_insights['combined_keywords'])}")
    print(f"Saved to: {output_file}")


if __name__ == '__main__':
    main()
