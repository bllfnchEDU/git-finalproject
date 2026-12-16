const FIRST_NAMES = [
  "Арон", "Бриана", "Гимли", "Эльвира", "Торин",
  "Лираэль", "Кассиан", "Мира", "Рагнар", "Сильвана",
];
const LAST_NAMES = [
  "Дарквуд", "Айронфорж", "Стормвинд", "Лавстар",
  "Брайтблейд", "Шэдоувейл", "Грейхарт", "Фаерстоун",
];
const STAT_NAMES = [
  "Сила", "Ловкость", "Телосложение",
  "Интеллект", "Мудрость", "Харизма",
];
const RACES = [
  "Человек", "Эльф", "Дворф", "Полурослик",
  "Гном", "Полуорк", "Тифлинг", "Драконорождённый",
];
const CLASSES = [
  "Воин", "Маг", "Плут", "Жрец",
  "Паладин", "Следопыт", "Бард", "Друид",
];

function randomChoice(items) {
  return items[Math.floor(Math.random() * items.length)];
}

function generateName() {
  return `${randomChoice(FIRST_NAMES)} ${randomChoice(LAST_NAMES)}`;
}

function rollDice(sides) {
  if (sides < 2) {
    throw new Error("У кубика должно быть минимум 2 грани");
  }
  return Math.floor(Math.random() * sides) + 1;
}

function assignStats() {
  const stats = {};
  for (const statName of STAT_NAMES) {
    const rolls = [rollDice(6), rollDice(6), rollDice(6), rollDice(6)];
    rolls.sort((a, b) => a - b);
    stats[statName] = rolls[1] + rolls[2] + rolls[3];
  }
  return stats;
}

function generateRace() {
  return randomChoice(RACES);
}

function generateClass() {
  return randomChoice(CLASSES);
}

function calculateModifier(statValue) {
  return Math.floor((statValue - 10) / 2);
}

function generateBackstory() {
  const beginnings = [
    "Вырос в деревне на границе королевства,",
    "Потерял семью во время нашествия драконов,",
    "Бежал из столичной тюрьмы,",
    "Был подкидышем в храме забытого бога,",
    "Служил наёмником в далёких землях,",
  ];
  const endings = [
    "и теперь ищет артефакт, способный всё исправить.",
    "и поклялся отомстить тем, кто его предал.",
    "и мечтает собрать собственную отважную команду.",
    "и надеется найти ответы в древних руинах.",
    "и странствует, пытаясь забыть своё прошлое.",
  ];
  return `${randomChoice(beginnings)} ${randomChoice(endings)}`;
}

function formatCharacterCard(name, race, charClass, stats, backstory) {
  const border = "=".repeat(40);
  const divider = "-".repeat(40);
  const lines = [border, ` ${name}`, ` ${race} | ${charClass}`, divider];
  for (const [statName, value] of Object.entries(stats)) {
    const modifier = calculateModifier(value);
    const sign = modifier >= 0 ? "+" : "";
    lines.push(
      ` ${statName.padEnd(14)}${String(value).padStart(3)}  (${sign}${modifier})`
    );
  }
  lines.push(divider, " История:", ` ${backstory}`, border);
  return lines.join("\n");
}

function main() {
  const name = generateName();
  const race = generateRace();
  const charClass = generateClass();
  const stats = assignStats();
  const backstory = generateBackstory();
  document.getElementById("output").textContent =
    formatCharacterCard(name, race, charClass, stats, backstory);
}

document.getElementById("generate-btn").addEventListener("click", main);
