Spawned_Tent = False
Yes_List = ["y", "yes", "ye", "yeah"]
No_List = ["n", "no", "nah"]

Tents = ["        _____\n       /    / \ \n      /    /   \ \n     /    /     \ \n    /____/      / \n   /     \     / \n  /   _   \   / \n /   / \   \ / \n|___/___\___|", "        _____\n       /    / \ \n      /    /   \ \n     /    /     \ \n    /____/      /\n   /     \     /\n  /   |   \   /\n /    |    \ /\n|_____|_____|"]

Spawn_Tent = input("Spawn a tent? : ")
if Spawn_Tent in Yes_List:
    print('\n' * 150)
    print(Tents[0])
if Spawn_Tent in No_List:
    exit()


def main():
    Close = input("Close? : ")
    if Close in Yes_List:
        print('\n' * 150)
        print(Tents[1])
    if Close in No_List:
        exit()

    Open = input("Open? : ")
    if Open in Yes_List:
        print('\n' * 150)
        print(Tents[0])
    if Open in No_List:
        exit()
    main()


main()

