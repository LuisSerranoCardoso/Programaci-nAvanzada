def is_leap_year(year: int) -> bool:
    """Indica si el año es bisiesto"""
    return (year % 400 == 0) or ((year % 4 == 0) and (year % 100 != 0))

def leap_years_between(start: int, end: int) -> list[int]:
    """Devuelve los años bisiestos entre start y end, ambos incluidos."""
    years = []

    for year in range(start, end + 1):
        if is_leap_year(year):
            years.append(year)

    return years

def main() -> None:
    """Comprobaciones"""

    start = int(input("Introduzca el año inicial: "))
    end = int(input("Introduzca el año final: "))

    if start > end:
        print("Error: el año incial no puede ser superior al final.")
        return

    if start < 1582:
        print("Aviso: el calendario gregoriano se introdujo en 1582.")
    
    years = leap_years_between(start, end)

    print(years)

    assert is_leap_year(1900) == False
    assert is_leap_year(2000) == True
    assert is_leap_year(2023) == False
    assert is_leap_year(2024) == True
    assert leap_years_between(2023, 2028) == [2024, 2028]
    assert leap_years_between(2024, 2024) == [2024]
    assert leap_years_between(2023, 2023) == []

if __name__ == "__main__":
    main()
