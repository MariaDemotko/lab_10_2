import argparse
import json
import sys
from datetime import datetime
from functools import wraps
from pathlib import Path

from src.lab_10_1 import Pipline, ShoppingCart, __version__
from src.lab_10_1.factories import (
    create_category_filter,
    create_discount_applier,
    create_tax_calculator,
)
from src.lab_10_1.factories.task1 import Operation, Product


def write_log(level: str, message: str) -> None:
    path = Path("data/app.log")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as log_file:
            log_file.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] [{level}] {message}\n")
    except OSError as error:
        print(f"Не удалось записать журнал {path}: {error}", file=sys.stderr)


def log_operation(operation: Operation) -> Operation:
    @wraps(operation)
    def run(products: list[Product]) -> list[Product]:
        result = operation(products)
        write_log("INFO", f"Операция {operation.__name__}. Товаров: {len(result)}")
        return result

    return run


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Обработка списка товаров из JSON.",
        epilog="Пример: python main.py -i data/input.json --percent 10",
    )
    parser.add_argument("-i", "--input", type=Path, required=True, help="Входной JSON")
    parser.add_argument(
        "-o", "--output", type=Path, default=Path("data/output.json"),
        help="Файл результата для process (по умолчанию data/output.json)",
    )
    parser.add_argument(
        "-m", "--mode", choices=("process", "analyze"), default="process",
        help="Режим работы (по умолчанию process)",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Показать промежуточные результаты",
    )
    parser.add_argument("--percent", type=float, help="Скидка в процентах, например 10")
    parser.add_argument("--category", type=str, help="Категория товаров")
    parser.add_argument("--rate", type=float, help="Налог в долях, например 0.2")
    return parser.parse_args()


def load_data(path: Path) -> list[Product]:
    if path.is_dir():
        raise IsADirectoryError("указан каталог, нужен файл")
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        message = "Входной файл пуст."
        print(f"Предупреждение: {message}", file=sys.stderr)
        write_log("WARNING", message)
        return []

    records = json.loads(text)
    if not isinstance(records, list):
        raise ValueError("ожидается список товаров")

    products = []
    for number, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise ValueError(f"товар №{number} должен быть объектом")
        price = record.get("price")
        name = record.get("name")
        category = record.get("category")
        if (
            type(price) not in (int, float)
            or not isinstance(name, str)
            or not isinstance(category, str)
        ):
            raise ValueError(
                f"у товара №{number} ожидаются число price и строки name и category"
            )
        products.append((price, name, category))
    return products


def save_data(path: Path, products: list[Product]) -> None:
    records = [
        {"price": price, "name": name, "category": category}
        for price, name, category in products
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def make_operations(args: argparse.Namespace) -> list[Operation]:
    operations = []
    if args.percent is not None:
        operations.append(create_discount_applier(args.percent))
    if args.category is not None:
        operations.append(create_category_filter(args.category))
    if args.rate is not None:
        operations.append(create_tax_calculator(args.rate))
    return [log_operation(operation) for operation in operations]


def mode_process(
    products: list[Product], operations: list[Operation], args: argparse.Namespace
) -> None:
    result = Pipline(operations).process(products, verbose=args.verbose)
    save_data(args.output, result)
    print(f"Результат сохранён в {args.output}")
    write_log("INFO", f"Результат сохранён в {args.output}")


def mode_analyze(
    products: list[Product], operations: list[Operation], args: argparse.Namespace
) -> None:
    cart = ShoppingCart(products)
    for operation in operations:
        cart(operation)
        if args.verbose:
            print(f"После операции {operation.__name__}: {cart}")
    print(f"Количество товаров: {len(cart)}")
    history = ", ".join(cart.history())
    print(f"История операций: {history or 'пусто'}")
    write_log("INFO", f"Анализ завершён. Товаров: {len(cart)}")


def run(args: argparse.Namespace) -> int:
    try:
        products = load_data(args.input)
    except OSError as error:
        message = f"Не удалось прочитать файл {args.input}: {error}"
        print(message, file=sys.stderr)
        write_log("ERROR", message)
        return 1
    except ValueError as error:
        message = f"Неверный формат файла {args.input}: {error}"
        print(message, file=sys.stderr)
        write_log("ERROR", message)
        return 3
    write_log("INFO", f"Загружен файл {args.input}. Товаров: {len(products)}")

    operations = make_operations(args)
    if not operations:
        message = "Операции не заданы."
        print(f"Предупреждение: {message}", file=sys.stderr)
        write_log("WARNING", message)

    if args.mode == "analyze":
        mode_analyze(products, operations, args)
    else:
        try:
            mode_process(products, operations, args)
        except (OSError, UnicodeError) as error:
            message = f"Не удалось записать файл {args.output}: {error}"
            print(message, file=sys.stderr)
            write_log("ERROR", message)
            return 2
    return 0


def main() -> int:
    args = parse_args()
    write_log("INFO", f"Запуск версии {__version__}")
    write_log("INFO", f"Аргументы: {args}")
    code = run(args)
    write_log("INFO", f"Код выхода: {code}")
    return code


if __name__ == "__main__":
    sys.exit(main())
