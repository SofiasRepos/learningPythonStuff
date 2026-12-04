clearConsole = lambda: print('\n' * 150)


def main():
    clearConsole()
    import random
    yeslist = ["yes", "y", "yeah"]
    nolist = ["no", "n"]
    restartlist = ["restart", "r", "reset"]

    Adjective = input("Adjective: ")
    print('\n' * 20)
    Creature = input("Creature/Item/Object: ")
    print('\n' * 20)
    clearConsole()

    def randombracket():
        Randomizer = ['1', '2', '3', '4', '5', '6']
        randoNumber = random.choice(Randomizer)

        if randoNumber == "1":
            print("Shut up you", Adjective, Creature)
        if randoNumber == "2":
            print("You are such a", Adjective, Creature, "that it hurts my head thinking about it")
        if randoNumber == "3":
            print("I cant believe how", Adjective, "of a", Creature, "you are")
        if randoNumber == "4":
            print("you are the most", Adjective, Creature, "that has ever lived")
        if randoNumber == "5":
            print("Can you just be quiet you", Adjective, Creature)
        if randoNumber == "6":
            print("Shut up")

    randombracket()


    def regenerator():
        Regen = input("Regen? (yes, no or restart)")
        if Regen in yeslist:
            clearConsole()
            randombracket()
            print('\n' * 20)
            regenerator()
            print('\n' * 20)
        if Regen in nolist:
            exit()
        if Regen in restartlist:
            main()

    print('\n' * 20)
    regenerator()
    print('\n' * 20)


main()
