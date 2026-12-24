# Задание 1. Вариант 8. Проверка сложности пароля.
# Если длина меньше 8 символов или отсутствуют цифры, буквы в разных
# регистрах, выбросить WeakPasswordError. Хранить пароль в виде * и причину.
# При успешной проверке вывести «Пароль принят».


class WeakPasswordError(Exception):
    def __init__(self, password: str, reason: str):
        self.password = "*" * len(password)
        self.reason = reason
        super().__init__(f"'{self.password}' -> {self.reason}")


def check_password(password: str) -> None:
    if len(password) < 8:
        raise WeakPasswordError(password, "меньше 8 символов")
    if not any(symbol.isdigit() for symbol in password):
        raise WeakPasswordError(password, "нет цифр")
    if not any(symbol.isupper() for symbol in password):
        raise WeakPasswordError(password, "нет заглавных букв")
    if not any(symbol.islower() for symbol in password):
        raise WeakPasswordError(password, "нет строчных букв")


def vvod_parolya() -> None:
    while True:
        try:
            check_password(input("Введите пароль: "))
        except WeakPasswordError as error:
            print(f"WeakPasswordError: {error}")
        else:
            print("Пароль принят.")
            break
