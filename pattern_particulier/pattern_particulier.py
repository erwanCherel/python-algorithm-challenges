import argparse
import json
import re
from pathlib import Path

def search_patterns_in_file(file_path, patterns):
    results = []
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            for pattern in patterns:
                for match in re.finditer(pattern, content):
                    results.append({
                        "file": file_path,
                        "pattern": pattern,
                        "offset": match.start()
                    })
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier {file_path}: {e}")
    return results

def main():
    parser = argparse.ArgumentParser(description="Recherche de motifs dans des fichiers.")
    parser.add_argument('-e', '--expression', action='append', required=True, help="Chaîne à rechercher")
    parser.add_argument('files', nargs='+', help="Fichiers à analyser")
    
    args = parser.parse_args()
    patterns = args.expression
    files = args.files
    
    all_results = []
    for file_path in files:
        if Path(file_path).is_file():
            all_results.extend(search_patterns_in_file(file_path, patterns))
        else:
            print(f"Fichier introuvable: {file_path}")
    
    print(json.dumps(all_results))

if __name__ == "__main__":
    main()