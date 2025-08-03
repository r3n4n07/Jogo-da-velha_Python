import random

fields = [[1,2,3], [4,5,6], [7,8,9]]
end_game = False
available_options = [1,2,3,4,5,6,7,8,9]


def display_fields():
    print("*", "-"*15, "*")
    print("| ", fields[0][0], " | ", fields[0][1], " | ", fields[0][2], " |")
    print("|", "-"*15, "|")
    print("| ", fields[1][0], " | ", fields[1][1], " | ", fields[1][2], " |")
    print("|", "-"*15, "|")
    print("| ", fields[2][0], " | ", fields[2][1], " | ", fields[2][2], " |")
    print("*", "-"*15, "*")

def mark_field(position, mark ):
    for row in range(len(fields)):
        for col in range(len(fields)):
            if position == fields[row][col]:
                fields[row][col] = mark
                del available_options[available_options.index(position)]

def check_winner():
    global end_game
    if fields[0][0] == fields[0][1] == fields[0][2]:
        print("*"*16,"\nO Jogador(a)", fields[0][0], "venceu!")
        end_game = True
    elif fields[1][0] == fields[1][1] == fields[1][2]:
        print("*"*16,"\nO Jogador(a)", fields[1][0], "venceu!")
        end_game = True
    elif fields[2][0] == fields[2][1] == fields[2][2]:
        print("*"*16,"\nO Jogador(a)", fields[2][0], "venceu!")
        end_game = True

    elif fields[0][0] == fields[1][0] == fields[2][0]:
        print("*"*16,"\nO Jogador(a)", fields[0][0], "venceu!")
        end_game = True
    elif fields[0][1] == fields[1][1] == fields[2][1]:
        print("*"*16,"\nO Jogador(a)", fields[0][1], "venceu!")
        end_game = True
    elif fields[0][2] == fields[1][2] == fields[2][2]:
        print("*"*16,"\nO Jogador(a)", fields[0][2], "venceu!")
        end_game = True

    elif fields[0][0] == fields[1][1] == fields[2][2]:
        print("*"*16,"\nO Jogador(a)", fields[0][0], "venceu!")
        end_game = True
    elif fields[0][2] == fields[1][1] == fields[2][0]:
        print("*"*16,"\nO Jogador(a)", fields[0][2], "venceu!")
        end_game = True
    elif len(available_options) == 0:
        print("*"*16,"\nEmpate!")
        end_game = True

    if end_game:
        display_fields()

while end_game != True:
    
    display_fields()
    try:
        my_number = int(input("Escolha um número: "))
        if my_number in available_options: 
            mark_field(my_number, "X")

            if len(available_options)<5:
                check_winner()

            if end_game == True:
                break
        else:
            print("Este número não está disponível")
            continue
    except:
        print("Erro inesperado, tente novamente!\n")
        continue

    machine_number = random.choice(available_options)
    mark_field(machine_number, "O")

    # After four moves, it starts checking who the winner is
    if len(available_options)<5:
            check_winner()

    


    
            

