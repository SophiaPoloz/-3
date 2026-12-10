from functools import reduce

data = [
    {"id": 1, "athlete": "Коваленко Олена", "sport": "Легка атлетика", "competition": "Кубок Києва", "score": 92.5},
    {"id": 2, "athlete": "Мельник Артем", "sport": "Плавання", "competition": "Чемпіонат України", "score": 88.0},
    {"id": 3, "athlete": "Коваленко Олена", "sport": "Легка атлетика", "competition": "Чемпіонат України", "score": 95.0},
    {"id": 4, "athlete": "Шевченко Дмитро", "sport": "Плавання", "competition": "Кубок Києва", "score": 84.5},
    {"id": 5, "athlete": "Бондар Софія", "sport": "Гімнастика", "competition": "Кубок Києва", "score": 97.2},
    {"id": 6, "athlete": "Мельник Артем", "sport": "Плавання", "competition": "Кубок Києва", "score": 90.1}
]


def print_table(records):
    if not records:
        print("Записів не знайдено.")
        return
    print(f"{'ID':<4} {'Спортсмен':<20} {'Вид спорту':<18} {'Змагання':<20} {'Результат':<10}")
    print("-" * 74)
    for r in records:
        print(f"{r['id']:<4} {r['athlete']:<20} {r['sport']:<18} {r['competition']:<20} {r['score']:<10.2f}")


def add_record(records, athlete, sport, competition, score):
    new_id = max((r["id"] for r in records), default=0) + 1
    records.append({
        "id": new_id,
        "athlete": athlete,
        "sport": sport,
        "competition": competition,
        "score": float(score)
    })
    return new_id


def delete_record(records, record_id):
    for i, r in enumerate(records):
        if r["id"] == record_id:
            records.pop(i)
            return True
    return False


def update_record(records, record_id, new_score):
    for r in records:
        if r["id"] == record_id:
            r["score"] = float(new_score)
            return True
    return False


def search_by_athlete(records, query):
    q = query.lower()
    return [r for r in records if q in r["athlete"].lower()]


def filter_by_sport(records, sport):
    return list(filter(lambda r: r["sport"].lower() == sport.lower(), records))


def calculate_stats(records):
    if not records:
        return None
    scores = list(map(lambda r: r["score"], records))
    total = reduce(lambda a, b: a + b, scores)
    return {
        "count": len(scores),
        "avg": total / len(scores),
        "min": min(scores),
        "max": max(scores)
    }


def group_by_competition(records):
    grouped = {}
    for r in records:
        comp = r["competition"]
        if comp not in grouped:
            grouped[comp] = []
        grouped[comp].append(r["score"])
    return {
        comp: {"count": len(vals), "avg": sum(vals) / len(vals), "max": max(vals)}
        for comp, vals in grouped.items()
    }


def get_top_results(records, n=3):
    sorted_records = sorted(records, key=lambda r: r["score"], reverse=True)
    return sorted_records[:n]


def set_operations_demo(records):
    kyiv_athletes = {r["athlete"] for r in records if r["competition"] == "Кубок Києва"}
    ukraine_athletes = {r["athlete"] for r in records if r["competition"] == "Чемпіонат України"}
    return {
        "union": kyiv_athletes | ukraine_athletes,
        "intersection": kyiv_athletes & ukraine_athletes,
        "difference": kyiv_athletes - ukraine_athletes
    }


def frequency_index(records):
    freq = {}
    for r in records:
        name = r["athlete"]
        freq[name] = freq.get(name, 0) + 1
    return freq


def main():
    while True:
        print("\n=== АНАЛІЗ СПОРТИВНИХ РЕЗУЛЬТАТІВ ===")
        print("1. Показати всі результати")
        print("2. Додати запис")
        print("3. Оновити результат за ID")
        print("4. Видалити запис за ID")
        print("5. Пошук за спортсменом")
        print("6. Фільтр за видом спорту (filter)")
        print("7. Загальна статистика (map + reduce)")
        print("8. Групування за змаганнями")
        print("9. Топ-3 результати (сортування + зріз)")
        print("10. Операції з множинами та частотний словник")
        print("0. Вихід")

        choice = input("Оберіть дію: ").strip()

        if choice == "1":
            print_table(data)
        elif choice == "2":
            athlete = input("Спортсмен: ").strip()
            sport = input("Вид спорту: ").strip()
            comp = input("Змагання: ").strip()
            score = float(input("Результат: ").strip())
            new_id = add_record(data, athlete, sport, comp, score)
            print(f"Додано запис з ID {new_id}.")
        elif choice == "3":
            rid = int(input("ID запису: ").strip())
            score = float(input("Новий результат: ").strip())
            print("Оновлено." if update_record(data, rid, score) else "Запис не знайдено.")
        elif choice == "4":
            rid = int(input("ID запису: ").strip())
            print("Видалено." if delete_record(data, rid) else "Запис не знайдено.")
        elif choice == "5":
            q = input("Введіть ім'я або прізвище: ").strip()
            print_table(search_by_athlete(data, q))
        elif choice == "6":
            s = input("Вид спорту: ").strip()
            print_table(filter_by_sport(data, s))
        elif choice == "7":
            stats = calculate_stats(data)
            if stats:
                print(f"Кількість: {stats['count']}, Середній: {stats['avg']:.2f}, Мін: {stats['min']:.2f}, Макс: {stats['max']:.2f}")
            else:
                print("Дані відсутні.")
        elif choice == "8":
            grouped = group_by_competition(data)
            for comp, info in grouped.items():
                print(f"{comp}: виступів — {info['count']}, середній бал — {info['avg']:.2f}, макс — {info['max']:.2f}")
        elif choice == "9":
            print_table(get_top_results(data, 3))
        elif choice == "10":
            sets = set_operations_demo(data)
            print("Усі спортсмени (об'єднання):", sets["union"])
            print("Виступали на обох змаганнях (перетин):", sets["intersection"])
            print("Тільки на Кубку Києва (різниця):", sets["difference"])
            print("Кількість виступів (словник частот):", frequency_index(data))
        elif choice == "0":
            break
        else:
            print("Невірний вибір.")


if __name__ == "__main__":
    main()
