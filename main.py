import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")

con.execute("""
CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")

data = [
    ("Бот для расписания", "Python", 240),
    ("Парсер новостей", "Python", 85),
    ("Калькулятор", "Python", 60),
    ("Анализ оценок", "Python", 410),
    ("Сайт класса", "JavaScript", 320),
    ("Игра «Змейка»", "JavaScript", 95),
    ("Учёт библиотеки", "Java", 780),
    ("Тест по физике", "Java", 130),
    ("Робот-считыватель", "C++", 520),
    ("Мини-шифровальщик", "C++", 70),
]

count = con.execute("SELECT COUNT(*) FROM projects").fetchone()[0]
if count == 0:
    con.executemany("INSERT INTO projects (name, category, value) VALUES (?, ?, ?)", data)
    con.commit()

print("Все записи:")
for row in con.execute("SELECT * FROM projects ORDER BY id").fetchall():
    print(row)

chosen_category = "Python"
print("\nКатегория Python:")
for row in con.execute("SELECT * FROM projects WHERE category = ?", (chosen_category,)).fetchall():
    print(row)

limit = 100
print("\nФильтр: больше 100 строк кода:")
for row in con.execute("SELECT * FROM projects WHERE value > ?", (limit,)).fetchall():
    print(row)

print("\nСортировка по убыванию количества строк:")
for row in con.execute("SELECT * FROM projects ORDER BY value DESC, id ASC").fetchall():
    print(row)

record_id = 2
new_value = 150
con.execute("UPDATE projects SET value = ? WHERE id = ?", (new_value, record_id))
con.commit()
print("\nПосле изменения:")
print(con.execute("SELECT * FROM projects WHERE id = ?", (record_id,)).fetchone())

record_id = 10
con.execute("DELETE FROM projects WHERE id = ?", (record_id,))
con.commit()
print("\nПосле удаления:")
for row in con.execute("SELECT * FROM projects ORDER BY id"):
    print(row)

con.close()