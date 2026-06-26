def celsius_fahrenheit(c):
    return c*9/5 + 32

def fahrenheit_celcius(f):
    return (f - 32)*5/9

while True:
    secim = input("\nC ~ F (1) | F ~ C (2) | Cixis (q): ")

    if secim.lower() == "q":
        print("Proqram dayandirildi.")
        break

    try:
        if secim == "1":
            celcius = float(input("Celcius: "))
            print(f"{celcius}°C = {celsius_fahrenheit(celcius):.1f}°F")
        elif secim == "2":
            fahrenheit = float(input("Fahrenheit: "))
            print(f"{fahrenheit}°F = {fahrenheit_celcius(fahrenheit):.1f}°C")
        else:
            print("Yanlis secim!")

    except ValueError:
        print("Reqem daxil edin!")