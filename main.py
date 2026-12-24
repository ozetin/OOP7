import logging

from zadaniya.zadanie_1 import vvod_parolya
from zadaniya.zadanie_2 import (
    DataFormatError,
    InvalidInputError,
    TrainList,
    UnknownCommandError,
)


def zadanie_2() -> None:
    trains = TrainList()
    while True:
        try:
            parts = input(">>> ").strip().split(maxsplit=1)
            if not parts:
                continue
            command = parts[0]
            argument = parts[1] if len(parts) == 2 else ""
            if command in ("select", "save", "load") and not argument:
                raise InvalidInputError("Укажите аргумент команды")
            if command in ("add", "list", "help", "exit") and argument:
                raise InvalidInputError("Эта команда не принимает аргументы")

            if command == "add":
                punkt = input("Пункт назначения: ")
                number = input("Номер поезда: ")
                time = input("Время отправления (ЧЧ:ММ): ")
                trains.add(punkt, number, time)
                logging.info("Добавлен поезд № %s", number)
            elif command == "list":
                print(trains)
                logging.info("Выведен список поездов")
            elif command == "select":
                found = trains.select(argument)
                if found:
                    print(trains.table(found))
                else:
                    print("Поезд с таким номером не найден")
                logging.info("Поиск по номеру %s: найдено %s", argument, len(found))
            elif command == "save":
                trains.save(argument)
                logging.info("Данные сохранены в %s", argument)
            elif command == "load":
                trains.load(argument)
                logging.info("Данные загружены из %s", argument)
            elif command == "help":
                print("add — добавить поезд")
                print("list — вывести список поездов")
                print("select <номер> — найти поезд по номеру")
                print("save <файл> — сохранить данные в XML")
                print("load <файл> — загрузить данные из XML")
                print("help — показать справку")
                print("exit — завершить работу")
                logging.info("Выведена справка")
            elif command == "exit":
                logging.info("Завершение работы")
                break
            else:
                raise UnknownCommandError(f"Неизвестная команда: {command}")
        except (InvalidInputError, DataFormatError, UnknownCommandError, OSError) as error:
            logging.error("%s: %s", type(error).__name__, error)
            print(f"Ошибка: {error}")


def main() -> None:
    logging.basicConfig(
        filename="program.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s: %(message)s",
        encoding="utf-8",
    )
    try:
        print("Задание 1")
        vvod_parolya()
        print("Задание 2. Введите help для списка команд.")
        zadanie_2()
    except (EOFError, KeyboardInterrupt):
        print("\nРабота завершена.")
        logging.info("Ввод завершён пользователем")


if __name__ == "__main__":
    main()
