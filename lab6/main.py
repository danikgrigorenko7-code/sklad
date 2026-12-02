def bmi(weight_kg: float, height_m: float) -> float:
    """Расчёт ИМТ: weight / height^2. Вес/рост <= 0 — ValueError."""
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("weight and height must be > 0")
    return weight_kg / (height_m ** 2)


def bmi_category(weight_kg: float, height_m: float) -> str:
    """Классификация ИМТ: underweight < 18.5; normal < 25; overweight < 30; иначе obesity."""
    value = bmi(weight_kg, height_m)
    if value < 18.5:
        return "underweight"
    if value < 25:
        return "normal"
    if value < 30:
        return "overweight"
    return "obesity"
