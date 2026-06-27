import json
import sys


def optimize_transactions(prices):
    if not prices or len(prices) < 2:
        return []

    transactions = []
    i = 0

    while i < len(prices) - 1:
        while i < len(prices) - 1 and prices[i] >= prices[i + 1]:
            i += 1

        if i == len(prices) - 1:
            break

        buy_index = i
        i += 1

        while i < len(prices) - 1 and prices[i] <= prices[i + 1]:
            i += 1

        sell_index = i
        i += 1

        if prices[sell_index] > prices[buy_index]:
            transactions.append(buy_index)
            transactions.append(sell_index)

    return transactions


def main():
    try:
        if len(sys.argv) > 1:
            try:
                with open(sys.argv[1], 'r') as f:
                    raw_input = f.read().strip()
            except FileNotFoundError:
                raw_input = sys.argv[1].strip()
        else:
            raw_input = sys.stdin.read().strip()

        if not raw_input:
            print(json.dumps([]))
            sys.exit(0)

        prices = json.loads(raw_input)

        if not isinstance(prices, list) or not all(isinstance(p, (int, float)) for p in prices):
            print(json.dumps([]))
            sys.exit(0)

        result = optimize_transactions(prices)
        print(json.dumps(result))

    except json.JSONDecodeError:
        print("Erreur : Entrée JSON invalide.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Erreur inattendue : {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()