# # Konwersja pliku jupyter notebook do pythona.
# Napisz program wczytujący plik `.ipynb` (tak naprawdę w formacie json), którego nazwa zostanie podana jako argument wywołania programu. Po wczytaniu należy przerobić listę komórek na listę napisów w następujący sposób: każdy wiersz tekstu z komórki typu "markdown" należy poprzedzić znakiem komentarza `# `, a z kolei z komórek typu "code" należy pozostawić tylko linie z kodem źródłowym, a pominąć całą resztę (w szczególności ewentualne wyjście). Tłumaczenia należy dokonać z użyciem funkcji `map` (zawartość jednej komórki tłumaczymy na jeden napis - zapewne wielolinijkowy). Do łączenia listy linii tekstu można użyć konstrukcji `"oddzielacz".join(lista)`. Warto dołożyć od siebie jeszcze tu i ówdzie dodatkowy znak końca wiersza `"\n"`. Można też na początku tekstu pochodzącego z każdego markdowna (albo kodu) dodać specjalny komentarz `"#%%\n"` - popularne IDE traktują plik pythonowski z takimi komentarzami, jakby składał się z komórek do kolejnego uruchamiania. Uzyskane napisy należy zapisać do pliku wyjściowego o takiej samej nazwie, jak plik wejściowy, ale z rozszerzeniem `.py` zamiast `.ipynb`. Do zapisania można użyć konstrukcji `print(*lista, file=plik)`, być może dodatkowo z odpowiednim `sep=` i/lub `end=`. Powstały plik powinien być poprawnym plikiem w Pythonie.
#
# Oprócz powyższego należy wypisać liczbę ćwiczeń, które są w treści notebooka. Ćwiczenia są w komórkach markdown, które w pierwszej linii zawierają ciąg `# Ćwiczenie`. Tę część należy wykonać za pomocą `filter` lub `reduce`. Jeśli użyjesz `filter`, to pamiętaj, że zamiast tworzyć listę tylko po to, by policzyć jej długość, można użyć triku podobnego do liczenia samogłosek w przykładzie z `sorted(..., key=...)` w scenariuszu. Jeśli chcesz skorzystać z reduce, to należy do licznika dodawać 1 lub 0, w zależności od wyniku testu "na ćwiczenie" (albo wynik samego testu - używając podobnego triku).
#
# Dla przykładowego pliku wejściowego `plik.ipynb` (zawartość poglądowa):
# ```
# <komórka markdown>
#    Ten program wypisuje "A kuku".
# <komórka code>
#    <kod>
#       print("A kuku")
#    <wyjście>
#       A kuku
# <komórka markdown>
#    ### Ćwiczenie 1
#    Napisz program wypisujący dwukrotnie "Ala ma kota" w osobnych wierszach.
# <komórka code>
#    <kod>
#      print("Ala ma kota")
#      print("Ala ma kota")
#    <wyjście>
#      Ala ma kota
#      Ala ma kota
# ```
# należy utworzyć plik wyjściowy `plik.py`, o następującej treści:
# ```
# # Ten program wypisuje "A kuku".
#
# print("A kuku")
#
# # ### Ćwiczenie 1
# # Napisz program wypisujący dwukrotnie "Ala ma kota" w osobnych wierszach.
#
# print("Ala ma kota")
# print("Ala ma kota")
#
# ```
# Program powinien też wypisać:
# ```
# Liczba ćwiczeń: 1
# ```
# Szczegóły specyfikacji zadania należy sobie dopracować samemu na przykład poprzez inspekcję pliku notebooka z dzisiejszych zajęć.



