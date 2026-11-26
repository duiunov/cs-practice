import json
from typing import Literal
from pydantic import BaseModel, ConfigDict, ValidationError

# 1
class KeyboardItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    model: Literal["office", "compact", "gaming"]
    layout: Literal["ru", "en", "ru_en"]
    color: Literal["black", "white", "gray"]
    connection: Literal["wired", "wireless"]


# 2
print("2")
records = [
    {"model": "compact", "layout": "ru_en", "color": "white", "connection": "wireless"},
    {"model": "office", "layout": "ru", "color": "black", "connection": "wired"},
    {"model": "ergonomic", "layout": "ru_en", "color": "white", "connection": "wireless"},
    {"model": "gaming", "layout": "de", "color": "blue", "connection": "wireless"},
]

for index, record in enumerate(records, start=1):
    try:
        KeyboardItem.model_validate(record)
        print(f"Запись {index}: VALID")
    except ValidationError:
        print(f"Запись {index}: INVALID")


# 3
print("\n3")

class OrderExtraction(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[KeyboardItem]
    needs_clarification: bool
    clarification_question: str | None


keyboard = KeyboardItem.model_validate(records[0])

order = OrderExtraction(
    items=[keyboard],
    needs_clarification=False,
    clarification_question=None,
)

print(type(order).__name__)
print(type(order.items[0]).__name__)
print(order.items[0].model)
print(order.items[0].layout)
print(order.items[0].color)
print(order.items[0].connection)
print(order.model_dump())


# 4
print("\n4")

# 4 1
order_1 = OrderExtraction(
    items=[
        KeyboardItem(
            model="office",
            layout="ru",
            color="black",
            connection="wired",
        ),
        KeyboardItem(
            model="compact",
            layout="ru_en",
            color="white",
            connection="wireless",
        ),
    ],
    needs_clarification=False,
    clarification_question=None,
)

# 4 2
order_2 = OrderExtraction(
    items=[],
    needs_clarification=True,
    clarification_question=(
        "Уточните, пожалуйста, какую модель клавиатуры (офисную или компактную), "
        "раскладку (ru, en или ru_en), цвет (чёрный, белый или серый) "
        "и тип подключения (проводное или беспроводное) вы хотите выбрать?"
    ),
)

print("Order 1:", order_1)
for i, item in enumerate(order_1.items, start=1):
    print(f"Позиция {i}: {item.model}, {item.layout}, {item.color}, {item.connection}")

print("Order 2:", order_2)


# 5
schema = OrderExtraction.model_json_schema()
with open("order_schema.json", "w", encoding="utf-8") as file:
    json.dump(schema, file, ensure_ascii=False, indent=2)

