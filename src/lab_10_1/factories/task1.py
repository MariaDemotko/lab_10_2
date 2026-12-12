from collections.abc import Callable

Product = tuple[float, str, str]
Operation = Callable[[list[Product]], list[Product]]


def create_discount_applier(percent: float) -> Operation:
    def first_funct(cost: list[Product]) -> list[Product]:
        result = []
        for price, name, category in cost:
            new_cost = price - (price * percent) / 100
            result.append((new_cost, name, category))
        return result

    return first_funct


def create_category_filter(category: str) -> Operation:
    def second_funct(things: list[Product]) -> list[Product]:
        result = []
        for item in things:
            if item[2] == category:
                result.append(item)
        return result

    return second_funct


def create_tax_calculator(rate: float) -> Operation:
    def third_funct(product: list[Product]) -> list[Product]:
        result = []
        for price, name, category in product:
            new_cost = price * (1 + rate)
            result.append((new_cost, name, category))
        return result

    return third_funct


def create_pipeline(operations: list[Operation]) -> Operation:
    def run(products: list[Product]) -> list[Product]:
        for operation in operations:
            products = operation(products)
        return products

    return run
