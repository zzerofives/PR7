def summa(a, b):
    return a + b


def skidka(cena, procent):
    if not 0 <= procent <= 90:
        raise ValueError("Скидка должна быть от 0 до 90")
    return round(cena * (1 - procent / 100), 2)


def srednee(values):
    if not values:
        raise ValueError("Пустой список")
    return sum(values) / len(values)
