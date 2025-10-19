print(r'''
*******************************************************************************
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⣿⣿⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣠⣤⣤⣤⣤⣤⣶⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⣤⣤⣤⣤⣄
⠙⠛⠛⠛⠛⠛⠛⣿⣿⣿⣿⣿⣿⣿⣿⠛⠛⠛⠛⠛⠛⠋
⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠈⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠿⣿⣿⣿⢿⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣶⣤⣀⠀⠙⠻⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣷⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣠⣤⣤⣿⣿⣿⣿⣿⣿⣤⣤⣄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠙⠛⠛⠛⠛⠛⠛⠛⠛⠛⠛⠋⠀⠀⠀⠀⠀
*******************************************************************************
''')
print("Bem-vindo(a) ao Rio de Janeiro.")
print("Sua missão é achar o tesouro.")
direcao = input("Você deseja ir à esquerda ou à direita? ")
if direcao[0] == "d":
    print("Infelizmente perdeu, my brother. Uma harpia congolesa te atacou. O RJ não é para amadores.")
elif direcao[0] == "e":
    lago = input("Meu nobre, tu chegasse no piscinão de Ramos. Vai dar uma nadada ou ignorar e passar reto? ")
    if lago[0] == "n":
        print("Sinto em lhe dizer que tu perdestes, camarada. Um urubu de 70 quilos tombou em você, te nocauteando no meio do piscinão, o que resultou em afogamento. Tá achando que a vida é um morango?")
    elif lago[0] == "i" or lago[0] == "p":
        casa = input("Patrão, tu chegou na comunidade. Três casas podem conter o tesouro: a Vermelha, a Azul e a Amarela. Vai querer entrar em qual delas? ")
        if casa[1] == "z":
            print("A contragosto de todos os espectadores, havia uma harpia jamaicana dentro da casa Azul. Game over pra tu.")
        elif casa[1] == "e":
            print("Escolheu a casa errada, meu rei. Foi entrar logo no lar dos cria do CV. Tá achando que a vida é um morango?")
        elif casa[1] == "m":
            print("Parabéns!!! Chegou no recôndito do Osama Bin Laden!!! A herança é tua. Mamãe dormiu fumaça subiu.")

