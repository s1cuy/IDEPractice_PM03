import json
from pathlib import Path


def total(price, quantity):
    # Проверяем исходные данные.
    if price < 0 or quantity <= 0:
        raise ValueError("Invalid order")
    return price * quantity


def save_order(price, quantity, path):
    # Считаем стоимость и сохраняем заказ в JSON.
    result = {"price": price, "quantity": quantity,
              "total": total(price, quantity)}
    Path(path).write_text(json.dumps(result), encoding="utf-8")
    return result


if __name__ == "__main__":
    order = save_order(350, 3, "result.json")
    print(order["total"])
