"""Генератор случайных персонажей для настольных ролевых игр."""
import random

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
