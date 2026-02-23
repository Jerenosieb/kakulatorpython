import obliczenia



while True:

    print("Kalkulator")
    print("Wybierz operacje:")
    print("1. Dodawanie")
    print("2. Odejmowanie")
    print("3. Mnozenie")
    print("4. Dzielenie")
    print("0. Zakoncz program")


    wybor = input("Wybierz opcje: ")

    if wybor == '0':
        print("Zamykanie kalkulatora. Do widzenia!")
        break

    elif wybor in ('1', '2', '3', '4'):
        try:
            num1 = float(input("Podaj pierwsza liczbe: "))
            num2 = float(input("Podaj druga liczbe: "))
        except ValueError:
            print("To nie jest prawidlowa liczba. Sprobuj ponownie.")
            continue

        if wybor == '1':
            print(f"Wynik: {num1} + {num2} = {obliczenia.dodawanie(num1, num2)}")
        elif wybor == '2':
            print(f"Wynik: {num1} - {num2} = {obliczenia.odejmowanie(num1, num2)}")
        elif wybor == '3':
            print(f"Wynik: {num1} * {num2} = {obliczenia.mnozenie(num1, num2)}")
        elif wybor == '4':
            print(f"Wynik: {num1} / {num2} = {obliczenia.dzielenie(num1, num2)}")
            
    else:
        print("Nieprawidlowy wybor.")