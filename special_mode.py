import new_file
import random
from PrintTable import print_table
invalid_input = "\033[91m▄▖  ▖▖  ▖ ▘▄   ▄▖  ▄▖  ▄▖  \n▐ ▛▌▌▌▀▌▌ ▌▌▌  ▐ ▛▌▙▌▌▌▐   \n▟▖▌▌▚▘█▌▙▖▌▙▘  ▟▖▌▌▌ ▙▌▐   \
                           \n▄▖▖ ▖▄▖▖▖▄▖  ▄▖▄▖▄▖▄▖▖ ▖   \n▐ ▛▖▌▙▌▌▌▐   ▌▌▌ ▐ ▌▌▛▖▌   \n▟▖▌▝▌▌ ▙▌▐   ▛▌▙▌▟▖▛▌▌▝▌   \033[0m" # this thing can print a big red "invalid input"
def special_run(colourblind):
    RPS = True
    RPS_mode = True
    while RPS:
        RPS_indicate = input("Do you want rock paper scissors ingame?(Y/N):")
        if RPS_indicate == "Y":
            RPS = False
            RPS_mode = True
        elif RPS_indicate == "N":
            RPS = False
            RPS_mode = False
        else:
            print(invalid_input)
    if colourblind:
        printR = "R"
        printG = "G"
        printB = "B"
    else:
        printR = "🔴"
        printG = "🟢"
        printB = "🔵"
    
    custom_indicate = False
    print("choose how many digits you want for the code!")

    while not custom_indicate:
        custom_column = input("Type an integer: ")
        try:
            custom_column = int(custom_column)
            if custom_column < 1:
                raise Exception("Sorry, no numbers below one")
            else:    
                custom_indicate = True
        except:
            print(invalid_input)
            
    preset = []
    for i in range(custom_column):
        #1=Red,2=Green,3=Blue
        preset.append(random.randint(1,3))
    preR = 0
    preB = 0
    preG = 0
    storeprint = []
    for i in range(len(preset)):
        if preset[i] == 1:
            preR += 1
        elif preset[i] == 3:
            preB += 1
        elif preset[i] == 2:
            preG += 1
    ha = [True]
    guess_store_set = []
    guess_store_set2 = []
    countprint = -1
    guess=[]
    print_example = ""
    if custom_column >= 10000:
        custom_column_display = 10000
    else:
        custom_column_display = custom_column
    for i in range(custom_column_display):
        print_example = print_example + "R "
    while ha[0]:
        ha = [True]
        print("input your guess now")
        print("SAMPLE: \033[91m" + print_example + "\033[0m")
        print("where R = red, B = Blue, G = Green")
        raw_guess = input().split()
        if all(item.isalpha() for item in raw_guess) and len(raw_guess) <= len(preset):
            guess1 = [item.upper() for item in raw_guess]
            if RPS_mode:
                random_RPS = random.randint(1,3)
                print("Let's play rock paper scissors with cpu!")
                print("If you lose, your input will be invalid")
                print("1=rock,2=paper,3=scissors")
                while True:
                    RPS_INPUT = input("make your move(1/2/3):")
                    sample_RPS = ["1", "2", "3"]
                    if RPS_INPUT in sample_RPS:
                        RPS_INPUT = int(RPS_INPUT) 
                        break
                    else:
                        print(invalid_input)
                if RPS_INPUT == random_RPS + 1 or (random_RPS == 3 and RPS_INPUT == 1):
                    guess1 = ["\033[91mSo sorry you lost\033[0m"]

        else:
            print(invalid_input)  # this thing can print a big red "invalid input"
            guess1 = ["This is punishment"]
        guessprint = guess1.copy()
        guess_store_set.append(guess1)
        ha = new_file.start(preset,preB,preG,preR,guess_store_set)
        guess_store_set2.append(ha)
        for i in range(len(guessprint)):
            if guessprint[i] == "R":
                guessprint[i] = printR
            elif guessprint[i] == "B":
                guessprint[i] = printB
            elif guessprint[i] == "G":
                guessprint[i] = printG
        guess.append(guessprint)
        countprint+=1

        headers = ["NUM","Guess","All  correct","Half correct"]
            
        table_rows = []

        for i in range(countprint, -1, -1):
            guess_str = " ".join(str(x) for x in guess[i])
            table_rows.append([i + 1,guess_str,guess_store_set2[i][1],guess_store_set2[i][2]])
        print_table(headers, table_rows)
    print("🥳🥳🥳🥳🥳🥳🥳you did it🎉🎉🎉🎉🎉🎉🎉")
    print("now start again!")