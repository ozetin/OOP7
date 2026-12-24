# Коллекция поездов: добавление, сортировка, поиск, табличный вывод,
# сохранение и загрузка XML. Ошибки структуры XML — DataFormatError.

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

from .exceptions import DataFormatError, InvalidInputError
from .models import Train, check_number


@dataclass
class TrainList:
    trains: list[Train] = field(default_factory=list)

    def add(self, punkt: str, number: str, time: str) -> None:
        self.trains.append(Train(punkt, check_number(number), time))
        self.sort()

    def sort(self) -> None:
        self.trains.sort(key=lambda train: train.number)

    def select(self, number: str) -> list[Train]:
        number_int = check_number(number)
        return [train for train in self.trains if train.number == number_int]

    def __str__(self) -> str:
        return self.table(self.trains)

    @staticmethod
    def table(trains: list[Train]) -> str:
        rows = [("Пункт назначения", "Номер", "Время отправления")]
        for train in trains:
            rows.append((train.punkt, str(train.number), train.time))
        widths = [max(len(row[i]) for row in rows) for i in range(3)]
        lines = []
        for row in rows:
            line = " | ".join(value.ljust(widths[i]) for i, value in enumerate(row))
            lines.append(line)
        return "\n".join(lines)

    def save(self, filename: str) -> None:
        root = ET.Element("trains")
        for train in self.trains:
            element = ET.SubElement(root, "train")
            ET.SubElement(element, "punkt").text = train.punkt
            ET.SubElement(element, "number").text = str(train.number)
            ET.SubElement(element, "time").text = train.time
        tree = ET.ElementTree(root)
        ET.indent(tree)
        tree.write(filename, encoding="utf-8", xml_declaration=True)

    def load(self, filename: str) -> None:
        try:
            root = ET.parse(filename).getroot()
            if root.tag != "trains":
                raise DataFormatError("Корневой элемент должен быть trains")
            result = TrainList()
            for element in root:
                tags = sorted(child.tag for child in element)
                if element.tag != "train" or tags != ["number", "punkt", "time"]:
                    raise DataFormatError("Неверная структура записи поезда")
                punkt = element.findtext("punkt", "")
                number = element.findtext("number", "")
                time = element.findtext("time", "")
                if any(len(child) for child in element):
                    raise DataFormatError("Вложенные элементы в полях поезда")
                result.add(punkt, number, time)
        except (ET.ParseError, InvalidInputError, ValueError, LookupError) as error:
            raise DataFormatError("Некорректный формат XML") from error
        self.trains = result.trains
