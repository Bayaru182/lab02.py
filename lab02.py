import sys
import timeit

print("Python:", sys.version.split()[0])
print("OS:", sys.platform)
print()

print("=== Эксперимент 1. Равенство и идентичность ===")

a = 100
b = 100
print("Числа 100 и 100:")
print("  a == b:", a == b)
print("  a is b:", a is b)
print("  id(a):", id(a), "id(b):", id(b))

x = 1000
y = 1000
print("Числа 1000 и 1000 (вне кэша):")
print("  x == y:", x == y)
print("  x is y:", x is y)
print("  id(x):", id(x), "id(y):", id(y))

s1 = "hello"
s2 = "hello"
print("Строки 'hello' и 'hello' (интернированы):")
print("  s1 == s2:", s1 == s2)
print("  s1 is s2:", s1 is s2)

s3 = "".join(["hel", "lo"])
print("Строка, собранная join (не интернирована):")
print("  s1 == s3:", s1 == s3)
print("  s1 is s3:", s1 is s3)
print("  id(s1):", id(s1), "id(s3):", id(s3))

none_value = None
print("Проверка is None:")
print("  none_value is None:", none_value is None)

print("\n=== Эксперимент 2. Результат операции и исходный объект ===")

number = 10
print("Число до операции: value =", number, "id =", id(number))
number = number + 5
print("Число после number = number + 5: value =", number, "id =", id(number))

text = "abc"
print("Строка до операции: value =", text, "id =", id(text))
text = text + "def"
print("Строка после text = text + 'def': value =", text, "id =", id(text))

print("\n=== Эксперимент 3. Строковые методы и неизменяемость ===")

original = "  Hello World  "
print("Исходная:", repr(original), "id =", id(original))

stripped = original.strip()
print("После strip():", repr(stripped), "id =", id(stripped))

lowered = stripped.lower()
print("После lower():", repr(lowered), "id =", id(lowered))

replaced = lowered.replace("world", "python")
print("После replace():", repr(replaced), "id =", id(replaced))

print("Исходная строка не изменилась:", repr(original), "id =", id(original))

print("\n=== Эксперимент 4. Размер чисел и строк ===")

for value in [0, 1, 255, 256, 1000, 10**18, 10**100]:
    print(f"Число {value!r}: sizeof = {sys.getsizeof(value)} байт")

for s in ["", "a", "hello", "hello world", "a" * 100, "a" * 1000]:
    print(f"Строка len={len(s)}: sizeof = {sys.getsizeof(s)} байт")

list_obj = [1, 2, 3]
print("Список [1, 2, 3]: sizeof =", sys.getsizeof(list_obj), "байт")

print("\n=== Эксперимент 5. Форматирование строк и измерение времени ===")

name = "Анна"
age = 21
city = "Томск"
university = "ТПУ"
group = "8В31"
subject = "Информатика"
lab = "№2"
score = 95
attempts = 1
teacher = "Кузнецов"
date = "2025"

concat_msg = (
    "Студент "
    + name
    + ", возраст "
    + str(age)
    + ", город "
    + city
    + ", университет "
    + university
    + ", группа "
    + group
    + ", дисциплина "
    + subject
    + ", лабораторная "
    + lab
    + ", оценка "
    + str(score)
    + ", попыток "
    + str(attempts)
    + ", преподаватель "
    + teacher
    + ", дата "
    + date
)

format_msg = (
    "Студент {}, возраст {}, город {}, университет {}, группа {}, "
    "дисциплина {}, лабораторная {}, оценка {}, попыток {}, "
    "преподаватель {}, дата {}"
).format(name, age, city, university, group, subject, lab, score, attempts, teacher, date)

f_msg = (
    f"Студент {name}, возраст {age}, город {city}, университет {university}, "
    f"группа {group}, дисциплина {subject}, лабораторная {lab}, оценка {score}, "
    f"попыток {attempts}, преподаватель {teacher}, дата {date}"
)

print("Конкатенация:", concat_msg)
print(".format():", format_msg)
print("f-строка:", f_msg)

number_repeats = 100_000

t_concat = timeit.timeit(
    lambda: (
        "Студент " + name + ", возраст " + str(age) + ", город " + city
        + ", университет " + university + ", группа " + group
        + ", дисциплина " + subject + ", лабораторная " + lab
        + ", оценка " + str(score) + ", попыток " + str(attempts)
        + ", преподаватель " + teacher + ", дата " + date
    ),
    number=number_repeats,
)

t_format = timeit.timeit(
    lambda: (
        "Студент {}, возраст {}, город {}, университет {}, группа {}, "
        "дисциплина {}, лабораторная {}, оценка {}, попыток {}, "
        "преподаватель {}, дата {}"
    ).format(name, age, city, university, group, subject, lab, score, attempts, teacher, date),
    number=number_repeats,
)

t_fstring = timeit.timeit(
    lambda: (
        f"Студент {name}, возраст {age}, город {city}, университет {university}, "
        f"группа {group}, дисциплина {subject}, лабораторная {lab}, оценка {score}, "
        f"попыток {attempts}, преподаватель {teacher}, дата {date}"
    ),
    number=number_repeats,
)

print(f"Конкатенация: {t_concat:.6f} с за {number_repeats} повторов")
print(f".format():    {t_format:.6f} с за {number_repeats} повторов")
print(f"f-строка:     {t_fstring:.6f} с за {number_repeats} повторов")
