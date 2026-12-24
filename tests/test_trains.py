import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from main import zadanie_2
from zadaniya.zadanie_2 import DataFormatError, InvalidInputError, Train, TrainList


class TestTrains(unittest.TestCase):
    def test_add_and_sort(self):
        trains = TrainList()
        trains.add("Москва", "20", "10:00")
        trains.add("Сочи", "5", "09:30")
        self.assertEqual([train.number for train in trains.trains], [5, 20])

    def test_select(self):
        trains = TrainList()
        trains.add("Москва", "20", "10:00")
        self.assertEqual(trains.select("20"), [Train("Москва", 20, "10:00")])
        self.assertEqual(trains.select("5"), [])

    def test_wrong_number(self):
        trains = TrainList()
        with self.assertRaises(InvalidInputError):
            trains.add("Москва", "abc", "10:00")
        with self.assertRaises(InvalidInputError):
            trains.select("abc")
        self.assertEqual(trains.trains, [])

    def test_number_range(self):
        with self.assertRaises(InvalidInputError):
            TrainList().add("Москва", "0", "10:00")

    def test_wrong_time(self):
        with self.assertRaises(InvalidInputError):
            TrainList().add("Москва", "20", "25:00")

    def test_table(self):
        trains = TrainList()
        trains.add("Москва", "20", "10:00")
        self.assertIn("Пункт назначения", str(trains))
        self.assertIn("Москва", str(trains))
        self.assertIn("10:00", str(trains))

    def test_save_load(self):
        trains = TrainList()
        trains.add("Москва", "20", "10:00")
        with TemporaryDirectory() as folder:
            filename = str(Path(folder) / "trains.xml")
            trains.save(filename)
            xml = Path(filename).read_text(encoding="utf-8")
            self.assertTrue(xml.startswith("<?xml"))
            loaded = TrainList()
            loaded.load(filename)
            self.assertEqual(loaded.trains, trains.trains)

    def test_wrong_xml(self):
        trains = TrainList()
        trains.add("Москва", "20", "10:00")
        with TemporaryDirectory() as folder:
            filename = Path(folder) / "bad.xml"
            filename.write_text("<trains><train/></trains>", encoding="utf-8")
            with self.assertRaises(DataFormatError):
                trains.load(str(filename))
            self.assertEqual(trains.trains, [Train("Москва", 20, "10:00")])

    def test_broken_xml(self):
        with TemporaryDirectory() as folder:
            filename = Path(folder) / "bad.xml"
            filename.write_text("<trains>", encoding="utf-8")
            with self.assertRaises(DataFormatError):
                TrainList().load(str(filename))

    def test_commands_and_logging(self):
        commands = [
            "wrong",
            "add",
            "Москва",
            "abc",
            "10:00",
            "add",
            "Москва",
            "20",
            "10:00",
            "select 20",
            "select 99",
            "exit",
        ]
        output = io.StringIO()
        with patch("builtins.input", side_effect=commands):
            with redirect_stdout(output), self.assertLogs(level="INFO") as logs:
                zadanie_2()
        self.assertIn("Неизвестная команда", output.getvalue())
        self.assertIn("Номер поезда должен быть целым числом", output.getvalue())
        self.assertIn("Москва", output.getvalue())
        self.assertIn("Поезд с таким номером не найден", output.getvalue())
        self.assertTrue(any("ERROR" in line for line in logs.output))
        self.assertTrue(any("Добавлен поезд" in line for line in logs.output))
