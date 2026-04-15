def check_ingredients(text):
    additives = {
        "E102": {"name": "Тартразин", "risk": "high"},
        "E110": {"name": "Сънсет жълто", "risk": "high"},
        "E124": {"name": "Понсо 4R", "risk": "high"},
        "E621": {"name": "MSG", "risk": "medium"},
        "E951": {"name": "Аспартам", "risk": "medium"},
        "E300": {"name": "Витамин C", "risk": "low"},
    }

    found = []

    words = text.upper().split()

    for word in words:
        if word in additives:
            found.append((word, additives[word]))

    return found


def print_results(results):
    for code, data in results:
        if data["risk"] == "high":
            symbol = "🔴"
        elif data["risk"] == "medium":
            symbol = "🟡"
        else:
            symbol = "🟢"

        print(f"{symbol} {code} - {data['name']} ({data['risk']})")


if __name__ == "__main__":
    text = input("Въведи съставки: ")
    results = check_ingredients(text)

    if results:
        print_results(results)
    else:
        print("Няма намерени добавки.")
