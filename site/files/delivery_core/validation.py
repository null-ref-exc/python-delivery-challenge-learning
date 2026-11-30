class ValidationError(ValueError):
    """A participant-facing validation error."""


def validate_data(couriers, tasks):
    for name, records, limit in (("Курьеры", couriers, 50), ("Заказы", tasks, 1000)):
        if not isinstance(records, list) or len(records) > limit:
            raise ValidationError(f"{name}: нужен список, не более {limit} элементов.")
        if name == "Курьеры" and not records:
            raise ValidationError("Нужен хотя бы один курьер.")
        ids = set()
        for item in records:
            if not isinstance(item, dict) or not {"id", "x", "y"} <= item.keys():
                raise ValidationError(f"{name}: ожидаются словари с id, x, y.")
            if type(item["id"]) is not int or item["id"] < 0 or item["id"] in ids:
                raise ValidationError(f"{name}: ID должны быть уникальными целыми числами >= 0.")
            ids.add(item["id"])
            if any(type(item[k]) is not int or not -10000 <= item[k] <= 10000 for k in ("x", "y")):
                raise ValidationError("Координаты должны быть целыми от -10000 до 10000.")


def validate_routes(couriers, tasks, routes):
    validate_data(couriers, tasks)
    if not isinstance(routes, dict):
        raise ValidationError("Решение должно вернуть словарь маршрутов. Не забыли return routes?")
    expected = {c["id"] for c in couriers}
    if any(type(k) is not int for k in routes) or set(routes) != expected:
        raise ValidationError("Ключи маршрутов должны совпадать с ID всех курьеров.")
    known, seen = {t["id"] for t in tasks}, set()
    for courier_id, route in routes.items():
        if not isinstance(route, list):
            raise ValidationError(f"Маршрут курьера {courier_id} должен быть списком ID заказов.")
        for task_id in route:
            if type(task_id) is not int or task_id not in known:
                raise ValidationError(f"Несуществующий или неверный ID заказа: {task_id!r}.")
            if task_id in seen:
                raise ValidationError(f"Заказ {task_id} назначен повторно.")
            seen.add(task_id)
    missing = known - seen
    if missing:
        raise ValidationError(f"Пропущены заказы: {sorted(missing)}.")
    return True
