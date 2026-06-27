import json
import sys
from collections import Counter


def analyze_hashtags(file_path) :
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier: {e}", file=sys.stderr)
        sys.exit(1)

    percentage_threshold = data.get("percentage_threshold", 0)
    tweets = data.get("tweets", [])

    all_hashtags = []
    for tweet in tweets:
        all_hashtags.extend(tweet.get("hashtags", []))

    if not all_hashtags:
        return []

    hashtag_counts = Counter(all_hashtags)

    total_hashtags = len(all_hashtags)

    threshold_count = (percentage_threshold / 100) * total_hashtags

    result = [hashtag for hashtag, count in hashtag_counts.items()
              if count >= threshold_count]

    return result


def main():
    if len(sys.argv) != 2:
        print("Usage: python script.py chemin_vers_fichier_json", file=sys.stderr)
        sys.exit(1)

    file_path = sys.argv[1]

    result = analyze_hashtags(file_path)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
