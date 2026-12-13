import random
import time
import statistics

def oddel() -> str:
    print("-" * 30)

def generuj_cislo(k: int) -> str:
    """Vygeneruj nahodne  cislo delky k v rozsahu 
        [10^k-1, 10^k]. k nesmi byt vice nez 10
        Parameters:
            k: Delka cisla, max 10!
        Returns:
        Nahodne cislo delky k nezacinajici nulou.
    """
    cislo = 0
    while len(set(str(cislo))) != k:
        cislo = random.randint(10**(k-1), 10**k)
    print(f"I've generated a random {k} digit number for you. "
          f"Let's play a bulls and cows game.")
    oddel()
    return str(cislo)

def zadej_tip(k: int) -> str:
    """Zadej tip a zkontroluj spravny format.
        Ocekavana delka {k} a ciselny format
        Parameters:
            k: ocekavana delka tipu hrace
        Returns:
        Tip hrace ve spravnem formatu.
    """
    while True:
        tip = input("Enter a number: ").strip()
        oddel()
        if len(tip) != k:
            print("Wrong length, try again!")
        elif not tip.isnumeric():
            print("Wrong format, use only numbers!")
        elif len(set(tip)) != k:
            print("Do not use duplicite digits! Try again!")
        else:
            break
    return tip

def vyhodnot_tip(tip: str, answer: str) -> list:
    """Porovna tip hrace s vygenerovanym cislem.
        Parameters:
            tip: Ctyrciselny tip hrace
            answer: Tajne cislo, ktere hleda
        Returns:
            Vraci list s vysledky [bulls, cows].
    """
    bulls = 0
    cows = 0
    for a,b in zip(tip, answer):
        if a == b:
            bulls += 1
        elif a in answer:
            cows += 1
    return [bulls, cows]

def vypis_vysledky(bulls: int, cows: int):
    """Vytiskne vysledky tipu se spravnou gramatikou
    Parameters:
        bulls: Pocet bulls dle tipu hrace
        cows: Pocet cows dle tipu hrace
    """
    if bulls == 1 and cows != 1:
        print(f"Hit {bulls} bull and {cows} cows!")
    elif bulls != 1 and cows == 1:
        print(f"Hit {bulls} bulls and {cows} cow!")
    else:
        print(f"Hit {bulls} bulls and {cows} cows!")

def ukaz_statistiky(skore: list, casy: list):
    """Vytiskne statistiky aktualni hry
        Parameters:
            skore: List se vsemi vysledky predchozich her
            casy: List se vsemi casy predchozich her
        """
    print(f"Best game was in {min(skore)} guesses.")
    print(f"Average number of guesses is {statistics.mean(skore):.1f}.")
    print(f"Fastest game was in "
          f"{min(casy)//60} minutes and "
          f"{min(casy)%60:.1f} seconds.")
    print(f"Average game took "
          f"{statistics.mean(casy)//60} minutes and "
          f"{statistics.mean(casy)%60:.1f} seconds.")
    oddel()
    
if __name__ == "__main__":
    skore = list()
    casy = list()
    print("Hi there!")
    oddel()
    while True: # opakovani hry
        start = time.perf_counter()
        delka = 4
        bullseye = generuj_cislo(delka)
        counter = 0
        while True: # opakovani hadani
            counter += 1
            result = vyhodnot_tip(zadej_tip(delka), bullseye)
            if result[0] != delka: # dokud je bulls < delka, cyklus se opakuje
                vypis_vysledky(result[0], result[1])
            else:
                end = time.perf_counter()
                if counter == 1:
                    print(f"Correct, you've guessed the right number in"
                          f"{counter:.1f} guess!")
                else:
                    print(f"Correct, you've guessed the right number in"
                          f"{counter:.1f} guesses!")
                print(f"It took you {end - start:.1f} seconds!")
                oddel()
                skore.append(counter)
                casy.append(end - start)
                break
        oddel()
        ukaz_statistiky(skore, casy)
        if input("For next round, type anything.\n" \
        "For exit, type 'Exit'\n").strip().lower() == "exit":
            break
        oddel()


 

        
        
        


