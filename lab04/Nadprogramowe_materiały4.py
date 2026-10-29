# # Dlaczego w Pythonie nie można w pełni funkcyjnie programować?
#
# Uwaga: uruchomienie tego notebooka spowoduje zapełnienie całej pamięci, co w labie skutkowało zawieszeniem się komputera. Aby się przed tym zabezpieczyć można uruchomić tego notebooka z ograniczeniem pamięci:
# ```bash
# systemd-run --scope -p MemoryMax=7500M --user jupyter notebook Nadprogramowe_materiały4.ipynb
# ```
#
# Informacje w tym notatniku są aktualne dla Pythona 3.14, ale może to ulec zmianie w przyszłości po wprowadzeniu ewentualnych optymalizacji.
#
# Po powyższym wstępie możemy przejść do odpowiedzi na główne pytanie - dlaczego w Pythonie nie można w pełni funkcyjnie programować. W skrócie odpowiedź to brak rekurencji ogonowej. Rozwińmy to jednak. W typowym języku funkcyjnym oczekujemy, że obliczenia będą oparte o wykonywanie funkcji. W szczególności, wiele standardowych funktorów jak `reversed` jest klasycznie zdefiniowanych jako funkcja.
#
# Spróbujmy zdefiniować `rev`, funkcyjną wersję `reversed`, która po kolei odkłada w każdym swoim rekurencyjnym wywołaniu pierwszy element z listy na początek akumulatora, a na koniec zwraca akumulator:

def rev(l, acc):
    match l:
        case [hd, *tl]:
            return rev(tl, [hd, *acc])
        case _:
            return acc

print(rev(list(range(5)), []))
print(rev(list(range(100)), [])[0])
print(rev(list(range(1000)), [])[0])
print(rev(list(range(10000)), [])[0])

# Otrzymaliśmy błąd zbyt mocno zagnieżdżonej rekurencji. Zobaczmy, jaki jest limit:

import sys
sys.getrecursionlimit()

# Zatem możemy mniej więcej 3000 razy wywołać funkcję w funkcji w funkcji... zanim otrzymamy ten błąd. Jest to zabezpieczenie w Pythonie chroniące przed przepełnieniem **stosu wywołań funkcji**. Wyjaśnijmy na czym to polega. W dużym uproszczeniu, w standardowych językach programowania wywołanie funkcji polega na:
#
# * odłożeniu na **stosie wywołań funkcji** informacji, gdzie funkcja została wywołana wraz z wartościami wszystkich zmiennych lokalnych,
# * wywołaniu tej funkcji,
# * po jej zakończeniu zdjęciu ze stosu informacji, gdzie funkcja została wywołana, wrócenia tam i przywrócenia wartości zmiennych lokalnych.
#
# Co by nie robić, pojedyncze wywołanie funkcji musi mieć kilkadziesiąt bajtów. W językach programowania zwykle na stos zarezerwowane jest kilkaset kilobajtów (Python) lub kilka megabajtów (C i inne natywnie wywoływane binarki).
#
# Zignorujmy zabezpieczenie Pythona i spróbujmy ponownie, ale tym razem załączmy jednocześnie program `top` aby sprawdzić zużycie pamięci:

sys.setrecursionlimit(999_999_999)
print(rev(tuple(range(30_000)), [])[0])

# ```
#     PID UŻYTK.    PR  NI    WIRT    REZ    WSP S  %CPU  %PAM     CZAS+ KOMENDA
#   15843 jw277632  20   0 8122428   7,0g  18816 R 100,0  45,4   0:46.35 python
# ```
# Jest to bardzo duże zużycie pamięci. Powodem jest to, że mamy 30000 zagnieżdżonych wywołań funkcji, w których zaalokowano nowe listy dla akumulatora i ogona, więc po drodze musimy przechować mniej więcej `30_000 * (30_000-1) / 2 == 449_985_000` liczb (plus samych list), z których każda ma po kilka bajtów.
#
# Należy tutaj zaznaczyć, że powyższa implementacja "iteracji" funkcji `rev` jest napisana w mało efektywny sposób, bo
# ```
#         case [hd, *tl]:
# ```
# powoduje przejście całej listy w czasie `O(n)` i stworzenie od nowa całego ogona, a
# ```
#             return rev(tl, [hd, *acc])
# ```
# tworzy jeszcze jedną listę z głowy i starej listy, również w czasie `O(n)`. Niemniej, to jest tylko problem ze złożonością czasową. W funkcyjnym języku programowania często przetwarza się i przekazuje dalej duże listy bez problemu. Prawdziwy problem jest taki, że Python zwracając `rev(tl, [hd, *acc])` już nigdy nie będzie potrzebował poprzedniej wartości wszystkich zmiennych w tej funkcji. Wykrywanie, kiedy można takie wartości zapomnieć, zapominanie ich i nie zapamietywanie, gdzie powrócić po wywołaniu z funkcji (bo i tak od razu mamy return) jest optymalizacją kompilatora zwaną rekurencją ogonową.
#
# W Pythonie do wersji 3.11 nie ma nawet namiastki rekurencji ogonowej i nawet najprostsze programy wrzucają wywołania funkcji na stos, który ma kilkaset kilobajtów. W wyniku optymalizacji wprowadzonej w Pythonie 3.11 w niektórych sytuacjach używa on ponownie ramki funkcji (informacja gdzie powrócić i część zmiennych lokalnych, ale wciąż pozostaje problem nie zwalniania pamięci. Więcej o tym pod koniec tego pliku.
#
# Napiszmy podobny program w języku OCaml:
# ```
# jw277632@white00:~$ ocaml
# OCaml version 5.3.0
# Enter #help;; for help.
#
# # let rec rev l acc = match l with
#     | [] -> acc
#     | hd::tl -> rev tl (hd::acc);;
# val rev : 'a list -> 'a list -> 'a list = <fun>
# # rev [1;2;3] [];;
# - : int list = [3; 2; 1]
# # List.init 10 (fun x -> x + 1);;
# - : int list = [1; 2; 3; 4; 5; 6; 7; 8; 9; 10]
# # List.hd(rev (List.init 100000000 (fun x -> x + 1)) []);;
# - : int = 100000000
# ```
# Widać, że radzi sobie z dużo większymi listami. Powodem nie jest tylko efektywniejsza reprezentacja listy. Zobaczmy, co się dzieje w assemblerze, używając narzędzia do analizy optymalizacji kodu, Godbolt (https://godbolt.org/z/oWdq7hqh7). Kluczowa część `rev` wygląda następująco:
# ```
# .L101:
#         testb   $1, %al  <-- sprawdza, czy jakieś bity są ustawione (prawdopodobnie czy lista jest pusta)
#         je      .L100    <-- jak nie jest pusta to skacze do .L100
#         movq    %rbx, %rax
#         ret              <-- kończy wywołanie funkcji
# .L100:
#         subq    $24, %r15
#         cmpq    (%r14), %r15     <-- porównuje jakieś liczby
#         jb      .L102            <-- w zależności od wyniku skacze do .L102
# .L104:
#         leaq    8(%r15), %rdi
#         movq    $2048, -8(%rdi)
#         movq    (%rax), %rsi
#         movq    %rsi, (%rdi)
#         movq    %rbx, 8(%rdi)
#         movq    8(%rax), %rax
#         movq    %rdi, %rbx
#         jmp     .L101            <-- zawsze skacze do .L101
# .L102:
#         call    caml_call_gc@PLT <-- uruchamia funkcję garbage collector
# .L103:
#         jmp     .L104            <-- skacze z powrotem do .L104
# ```
# Bez wchodzenia w szczegóły widać wyżej, że OCamlowa funkcja raz się wywołuje i nie woła samej siebie. Woła tylko garbage collector OCamla, wewnętrzny system do zwalniania nieużywanej pamięci, który nie gra tutaj roli. Zamiast tego wywołuje w pętli: L101, L100, L104, L101, L104, ..., L101 (czasami odwiedzając L102 i L103 po drodze do L104). Jest to nic innego jak assemblerowa implementacja pętli. Rekurencja - wywoływanie przez funkcję samej siebie (za pomocą `call`) - została zoptymalizowana do pętli.
#
# Jest to możliwe, bo naszą funkcję `rev` można przepisać na właśnie taką pętlę:

def rev2(orig_l):
    acc = []
    l = orig_l
    # Tutaj jest nasze .L101 z le w while.
    while l:
        # Tutaj jest nasze .L104.
        l, acc = l[1:], [l[0], *acc]
    # A tutaj jest nasz ret z .L101.
    return acc

print(rev2([1,2,3]))

# W tym przypadku ponownie używamy wszystkie zmienne (w szczególności `l` i `acc`) i nie wrzucamy na stos żadnych wywołań funkcji (bo nic nie wołamy), więc zużycie pamięci pozostaje w miarę stałe (w miarę, bo nie są od razu usuwane tymczasowe wersje list - w OCamlu właśnie taką rolę spełniał garbage collector wołany czasem w .L102). Brak tej optymalizacji powoduje, że w przypadku wielu programów nie jest możliwe oparcie w 100% swoich obliczeń na wywołaniach funkcji.

# ## Namiastka rekurencji ogonowej
#
# Jak wspomniano wyżej, w Pythonie 3.11 znalazła się optymalizacja, która jednak umożliwia praktyczne wykorzystanie głębokiej rekurencji w niektórych przypadkach. Jest to używanie ponownie ramek funkcji (informacji o wywołaniu i zmiennych lokalnych). Szczegóły tu: https://docs.python.org/3.11/whatsnew/3.11.html#faster-runtime, z czego najważniejsze to "In 3.11, when CPython detects Python code calling another Python function, it sets up a new frame, and “jumps” to the new code inside the new frame. This avoids calling the C interpreting function altogether." W praktyce oznacza to, że z pomocą `setrecursionlimit` można najprostsze funkcje na małych typach używać rekurencyjnie. Nie jest to bardzo szybkie, ale jest taka opcja. Należy jednak uważać, bo nie jest to prawdziwa rekurencja ogonowa i działa tylko dlatego, że nie zużywa jednego konkretnego małego bloku pamięci - stosu wywołań funkcji.
#
# Pokażmy to na przykładzie liczenia potęgi liczb modulo 7:

import sys
sys.setrecursionlimit(999_999_999)

def power_mod_7(n, k):
    def f(k, acc):
        return acc if k <= 0 else f(k - 1, acc * n % 7)
    return f(k, 1)

print(power_mod_7(2, 2)) # 4 % 7
print(power_mod_7(2, 3)) # 8 % 7
print(power_mod_7(2, 10_000_000))

# Działa. Z kolei uruchomienie powyższego kodu na Pythonie 3.9 powoduje szybkie przepełnienie stosu:
# ```
# >>> print(power_mod_7(2, 10_000_000))
# Segmentation fault (core dumped)
# ```

