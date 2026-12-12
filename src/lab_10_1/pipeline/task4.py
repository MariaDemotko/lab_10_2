from collections.abc import Iterator

from ..factories.task1 import Operation, Product


class Pipline:
    def __init__(self, operation: list[Operation]) -> None:
        self._operation = list(operation)

    def process(self, items: list[Product], verbose: bool = True) -> list[Product]:
        current = items
        for operation in self._operation:
            current = operation(current)
            if verbose:
                print(f"После операции {operation.__name__}:")
                for item in current:
                    print(f"    {item}")
        return current

    def __len__(self) -> int:
        return len(self._operation)

    def __iter__(self) -> Iterator[Operation]:
        return iter(self._operation)
