import sys
import json
import math


def main(buildings):
    result = 0
    highest_building_seen = 0

    for building in reversed(buildings):
        height = building["height"]
        exposed_floors = max(0, height - highest_building_seen)

        if exposed_floors > 0:
            for apartment in building["floor_layout"]:
                if "E" in apartment["orientations"]:
                    current_rent = apartment["monthly_rent"]
                    result += (math.ceil(current_rent * 1.05) - current_rent) * exposed_floors * 12

        highest_building_seen = max(highest_building_seen, height)

    return result


if __name__ == '__main__':
    try:
        buildings = json.loads(sys.argv[1])
        print(main(buildings) if buildings else 0)
    except (IndexError, json.JSONDecodeError):
        print("Erreur : données JSON invalides", file=sys.stderr)
        sys.exit(1)