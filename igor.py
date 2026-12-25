"""
Ты дошёл. Но дверь ещё закрыта.

Пароль: два слова слитно, по-русски, маленькими буквами.

Первое: у меня есть города, но нет домов,
есть реки, но нет воды. Что я?

Второе лежит там, куда компьютер не смотрит.
"""

# Нечего тут искать, обычный импорт
import hashlib

# Обрати лучше внимание на пароль
DATA = bytes.fromhex(
    "7d53543073895b9d23a8bac6823fd69dfe5f019a64cefe94e673063f"
    "9ea5f911d28c4c441238d2a44cbd5923c5980d861475dfa9ef912a10"
    "7cb0473dcdaaa5cbc5be9deb809adb18c27945aab06bcc021ad393a3"
    "e096b50b"
)


# Расшифровка идёт блоками SHA-256
def stream(password, size):
    out, block = b"", 0
    while len(out) < size:
        out += hashlib.sha256(f"{password}:{block}".encode()).digest()
        block += 1
    return out[:size]


# А с неверным паролем выйдет только мусор
password = input("Пароль: ").strip().lower()
result = bytes(a ^ b for a, b in zip(DATA, stream(password, len(DATA))))

try:
    print(result.decode())
except UnicodeDecodeError:
    print("Мимо. Дверь не открылась.")
