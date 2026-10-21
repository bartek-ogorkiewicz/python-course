def dodaj_aktywnosc(aktywnosci, nazwa, czas):
    if nazwa not in aktywnosci:
        aktywnosci[nazwa] = []
    aktywnosci[nazwa].append(czas)


def laczny_czas(aktywnosci, nazwa):
    return sum(aktywnosci.get(nazwa, []))


def top_aktywnosc(aktywnosci, n=3):
    sumy = [(nazwa, sum(czasy)) for nazwa, czasy in aktywnosci.items()]
    sumy.sort(key=lambda para: para[1], reverse=True)
    return sumy[:n]


aktywnosci = {}

while True:
    print("\nŚLEDZENIE CZASU")
    print("1. Dodaj aktywność")
    print("2. Pokaż czas dla aktywności")
    print("3. Pokaż Top 3 aktywności")
    print("4. Wyjdź")

    wybor = input("Wybierz opcję (1-4): ").strip()

    if wybor == "1":
        nazwa = input("Podaj nazwę aktywności: ").strip()
        if not nazwa:
            print("Nazwa nie może być pusta")
            continue
        czas = float(input("Podaj spędzony czas (w minutach): "))
        if czas <= 0:
            print("Czas musi być dodatni")
        else:
            dodaj_aktywnosc(aktywnosci, nazwa, czas)
            print(f"Dodano {czas} do '{nazwa}'")

    elif wybor == "2":
        nazwa = input("Podaj nazwę aktywności: ").strip()
        suma = laczny_czas(aktywnosci, nazwa)
        if suma > 0:
            print(f"Łączny czas dla '{nazwa}': {suma}")
        else:
            print(f"Brak zapisanego czasu dla aktywności '{nazwa}'")

    elif wybor == "3":
        top = top_aktywnosc(aktywnosci)
        if not top:
            print("Brak zapisanych aktywności")
        else:
            print("\nTop aktywności:")
            miejsce = 1
            for para in top:
                print(f"{miejsce}. {para[0]}: {para[1]}")
                miejsce += 1

    elif wybor == "4":
        print("Koniec programu")
        break
    else:
        print("Nieprawidłowy wybór, spróbuj ponownie")
