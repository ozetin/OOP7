# Задание 2. Вариант 8. Учёт поездов с поиском по номеру.
# Запись хранит пункт назначения, номер поезда и время отправления.

from dataclasses import dataclass
from datetime import datetime

from .exceptions import InvalidInputError


def check_number(number: str) -> int:
    try:
        number_int = int(number)
    except ValueError as error:
        raise InvalidInputError("Номер поезда должен быть целым числом") from error
    if number_int <= 0:
        raise InvalidInputError("Номер поезда должен быть положительным")
    return number_int


@dataclass(frozen=True)
class Train:
    punkt: str
    number: int
    time: str

    def __post_init__(self) -> None:
        if not self.punkt.strip():
            raise InvalidInputError("Пункт назначения не может быть пустым")
        if not isinstance(self.number, int) or self.number <= 0:
            raise InvalidInputError("Номер должен быть положительным целым числом")
        try:
            time = datetime.strptime(self.time, "%H:%M")
        except ValueError as error:
            raise InvalidInputError("Время должно быть в формате ЧЧ:ММ") from error
        if time.strftime("%H:%M") != self.time:
            raise InvalidInputError("Время должно быть в формате ЧЧ:ММ")
