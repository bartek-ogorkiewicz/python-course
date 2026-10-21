# Źródła powitań:
# łacina: https://en.wiktionary.org/wiki/salve
# esperanto: https://en.wiktionary.org/wiki/saluton
# japoński: https://en.wiktionary.org/wiki/こんにちは
# fiński: https://en.wiktionary.org/wiki/hei
# suahili: https://en.wiktionary.org/wiki/jambo


def tekstPowitania(język):
    if język == "la":
        return "Salve!"
    elif język == "eo":
        return "Saluton!"
    elif język == "ja":
        return "こんにちは!"
    elif język == "fi":
        return "Hei!"
    elif język == "sw":
        return "Jambo!"
    else:
        return "Nie znam języka: " + język


def powitanie():
    print("Dostępne języki:")
    print("la - łacina")
    print("eo - esperanto")
    print("ja - japoński")
    print("fi - fiński")
    print("sw - suahili")
    wybor = input("Podaj wybrany język: ")
    print(tekstPowitania(wybor))


powitanie()
