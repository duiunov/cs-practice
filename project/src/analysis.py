import os
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_cars

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "source.csv")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")

def get_average_price(cars):
    total = sum(car["price"] for car in cars)
    return total / len(cars)

def get_most_expensive_category(cars):
    totals = {}
    counts = {}
    for car in cars:
        cat = car["symboling"]
        totals[cat] = totals.get(cat, 0) + car["price"]
        counts[cat] = counts.get(cat, 0) + 1

    averages = {cat: totals[cat] / counts[cat] for cat in totals}
    best_cat = max(averages, key=averages.get)
    return best_cat, averages

def get_price_by_order(cars):
    groups = {"до 100": [], "100-150": [], "150-200": [], "200+": []}
    for car in cars:
        eng = car["engine_size"]
        if eng < 100:
            groups["до 100"].append(car["price"])
        elif eng < 150:
            groups["100-150"].append(car["price"])
        elif eng < 200:
            groups["150-200"].append(car["price"])
        else:
            groups["200+"].append(car["price"])
    return {k: sum(v) / len(v) for k, v in groups.items() if v}

def compare_two_groups(cars, cat_a, cat_b):
    prices_a = [c["price"] for c in cars if c["symboling"] == cat_a]
    prices_b = [c["price"] for c in cars if c["symboling"] == cat_b]
    return sum(prices_a) / len(prices_a), sum(prices_b) / len(prices_b)

def calc_price_per_hp(cars):
    ratios = [car["price"] / car["horsepower"] for car in cars]
    return sum(ratios) / len(ratios)

cars = load_cars(DATA_PATH)

row_count = len(cars)
avg_price = get_average_price(cars)
best_cat, avg_by_cat = get_most_expensive_category(cars)
avg_by_engine = get_price_by_order(cars)
avg_cat_0, avg_cat_3 = compare_two_groups(cars, "0", "3")
avg_price_per_hp = calc_price_per_hp(cars)

lines = [
    f"Строк в файле: {row_count}",
    f"Средняя цена автомобиля: {avg_price:.2f} $",
    f"Самый дорогой класс риска (symboling): {best_cat} ({avg_by_cat[best_cat]:.2f} $)",
    f"Средняя цена для двигателей 200+: {avg_by_engine['200+']:.2f} $",
    f"Сравнение классов риска: класс 0 = {avg_cat_0:.2f} $, класс 3 = {avg_cat_3:.2f} $",
    f"Средняя цена за 1 л.с.: {avg_price_per_hp:.2f} $/л.с.",
]

output = "\n".join(lines)
print(output)

os.makedirs(RESULTS_DIR, exist_ok=True)
with open(os.path.join(RESULTS_DIR, "answers.txt"), "w", encoding="utf-8") as f:
    f.write(output + "\n")

values = np.array([car["price"] for car in cars])
print(values.shape)
print(values.mean(), values.max())
above_average = values[values > values.mean()]
print(len(above_average))

table = np.array([[car["horsepower"], car["price"]] for car in cars])
print(table.shape)
print(table[:3, :2])

os.makedirs(CHARTS_DIR, exist_ok=True)

# 1. Линия — средняя цена по объёму двигателя
fig, ax = plt.subplots()
ax.plot(list(avg_by_engine.keys()), list(avg_by_engine.values()), marker="o")
ax.set_title("Средняя цена по объёму двигателя")
ax.set_xlabel("Объём двигателя (куб. дюймы)")
ax.set_ylabel("Средняя цена, $")
fig.savefig(os.path.join(CHARTS_DIR, "1_by_engine.png"), dpi=160, bbox_inches="tight")
plt.close(fig)

# 2. Столбцы — средняя цена по категориям
fig, ax = plt.subplots()
sorted_cats = sorted(avg_by_cat.keys(), key=int)
cat_vals = [avg_by_cat[c] for c in sorted_cats]
ax.bar(sorted_cats, cat_vals)
ax.set_ylim(bottom=0)
ax.set_title("Средняя цена по классу риска")
ax.set_xlabel("Класс риска (symboling)")
ax.set_ylabel("Средняя цена, $")
fig.savefig(os.path.join(CHARTS_DIR, "2_by_category.png"), dpi=160, bbox_inches="tight")
plt.close(fig)

# 3. Гистограмма — распределение цен
fig, ax = plt.subplots()
prices = [c["price"] for c in cars]
ax.hist(prices, bins=15, edgecolor="black")
ax.set_title("Распределение цен на автомобили")
ax.set_xlabel("Цена, $")
ax.set_ylabel("Количество автомобилей")
fig.savefig(os.path.join(CHARTS_DIR, "3_price_hist.png"), dpi=160, bbox_inches="tight")
plt.close(fig)

# 4. Точки (scatter) — мощность vs цена
fig, ax = plt.subplots()
hp = [c["horsepower"] for c in cars]
ax.scatter(hp, prices, alpha=0.7)
ax.set_title("Зависимость цены от мощности")
ax.set_xlabel("Мощность, л.с.")
ax.set_ylabel("Цена, $")
fig.savefig(os.path.join(CHARTS_DIR, "4_hp_vs_price.png"), dpi=160, bbox_inches="tight")
plt.close(fig)




