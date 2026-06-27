import json
import sys


def load_sessions(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def create_events(sessions):
    events = []
    for session in sessions:
        events.append((session["start"], +1))
        events.append((session["end"], -1))
    return events


def calculate_rooms(events):
    events.sort(key=lambda x: (x[0], x[1]))
    number_rooms = 0
    max_rooms = 0
    for _, change in events:
        number_rooms += change
        max_rooms = max(max_rooms, number_rooms)
    return max_rooms


def main():
    if len(sys.argv) < 2:
        print("Erreur : veuillez fournir le chemin du fichier JSON en argument.")
        sys.exit(1)

    test_file = sys.argv[1]

    sessions = load_sessions(test_file)

    events = create_events(sessions)

    max_rooms = calculate_rooms(events)

    print(json.dumps(max_rooms))


if __name__ == "__main__":
    main()
