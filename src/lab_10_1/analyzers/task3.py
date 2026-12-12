from ..factories.task1 import Operation, Product


class ShoppingCart:
    def __init__(self, items: list[Product]) -> None:
        self._items = items
        self._history = []

    def __call__(self, operation: Operation) -> None:
        self._items = operation(self._items)
        self._history.append(operation.__name__)

    def __len__(self) -> int:
        return len(self._items)

    def __str__(self) -> str:
        hist = "; ".join(
            f"{name} ({price:.2f} , {category})"
            for price, name, category in self._items[:3]
        )
        fix = f" … и ещё {len(self._items) - 3}" if len(self._items) > 3 else ""
        return f"ShoppingCart[{len(self._items)} шт.]: {hist}{fix}"

    def history(self) -> list[str]:
        return self._history
