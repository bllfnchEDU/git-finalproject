"""Генератор случайных персонажей для настольных ролевых игр."""
import random
import sys

FIRST_NAMES = [
    "Арон", "Бриана", "Гимли", "Эльвира", "Торин",
    "Лираэль", "Кассиан", "Мира", "Рагнар", "Сильвана",
]
LAST_NAMES = [
    "Дарквуд", "Айронфорж", "Стормвинд", "Лавстар",
    "Брайтблейд", "Шэдоувейл", "Грейхарт", "Фаерстоун",
]


def generate_name():
    """Возвращает случайное имя персонажа."""
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"


def roll_dice(sides):
    """Эмулирует бросок кубика с заданным числом граней."""
    if sides < 2:
        raise ValueError("У кубика должно быть минимум 2 грани")
    return random.randint(1, sides)

STAT_NAMES = [
    "Сила", "Ловкость", "Телосложение",
    "Интеллект", "Мудрость", "Харизма",
]


def assign_stats():
    """Бросает 4d6 для каждой характеристики, отбрасывая минимум."""
    stats = {}
    for stat_name in STAT_NAMES:
        rolls = sorted(roll_dice(6) for _ in range(4))
        stats[stat_name] = sum(rolls[1:])
    return stats

RACES = [
    "Человек", "Эльф", "Дворф", "Полурослик",
    "Гном", "Полуорк", "Тифлинг", "Драконорождённый",
]


def generate_race():
    """Возвращает случайную расу персонажа."""
    return random.choice(RACES)

CLASSES = [
    "Воин", "Маг", "Плут", "Жрец",
    "Паладин", "Следопыт", "Бард", "Друид",
]


def generate_class():
    """Возвращает случайный класс персонажа."""
    return random.choice(CLASSES)


def calculate_modifier(stat_value):
    """Считает модификатор характеристики по правилам D&D."""
    return (stat_value - 10) // 2


def generate_backstory():
    """Собирает короткую историю из случайного начала и конца."""
    beginnings = [
        "Вырос в деревне на границе королевства,",
        "Потерял семью во время нашествия драконов,",
        "Бежал из столичной тюрьмы,",
        "Был подкидышем в храме забытого бога,",
        "Служил наёмником в далёких землях,",
    ]
    endings = [
        "и теперь ищет артефакт, способный всё исправить.",
        "и поклялся отомстить тем, кто его предал.",
        "и мечтает собрать собственную отважную команду.",
        "и надеется найти ответы в древних руинах.",
        "и странствует, пытаясь забыть своё прошлое.",
    ]
    return f"{random.choice(beginnings)} {random.choice(endings)}"


def format_character_card(name, race, char_class, stats, backstory):
    """Собирает текстовую карточку персонажа."""
    border = "=" * 40
    divider = "-" * 40
    lines = [border, f" {name}", f" {race} | {char_class}", divider]
    for stat_name, value in stats.items():
        modifier = calculate_modifier(value)
        lines.append(f" {stat_name:<14}{value:>3}  ({modifier:+d})")
    lines += [divider, " История:", f" {backstory}", border]
    return "\n".join(lines)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    name = generate_name()
    race = generate_race()
    char_class = generate_class()
    stats = assign_stats()
    backstory = generate_backstory()
    print(format_character_card(name, race, char_class, stats, backstory))


if __name__ == "__main__":
    main()
