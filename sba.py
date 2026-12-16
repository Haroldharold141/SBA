if True:
    import new_file
    import random
    print("welcome to the game")
    print("this is Master Mine")
    from PrintTable import print_table
while True:

    preset = []
    for i in range(4):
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
    while ha[0]:
        ha = [True]
        print("input your guess now")
        print("SAMPLE: \033[91mR R R R\033[0m")
        print("where R = red, B = Blue, G = Green")
        guess1 = input().split()
        guessprint = guess1.copy()
        guess_store_set.append(guess1)
        ha = new_file.start(preset,preB,preG,preR,guess_store_set)
        guess_store_set2.append(ha)
        for i in range(len(guessprint)):
            if guessprint[i] == "R":
                guessprint[i] = "🔴"
            elif guessprint[i] == "B":
                guessprint[i] = "🔵"
            elif guessprint[i] == "G":
                guessprint[i] = "🟢"
        guess.append(guessprint)
        countprint+=1
        if guess_store_set2[countprint][0]:
            headers = ["NUM","Guess","All  correct","Half correct"]
            
        table_rows = []

        for i in range(countprint, -1, -1):
            guess_str = " ".join(str(x) for x in guess[i])
            table_rows.append([i + 1,guess_str,guess_store_set2[i][1],guess_store_set2[i][2]])
        print_table(headers, table_rows)
    print("🥳🥳🥳🥳🥳🥳🥳you did it🎉🎉🎉🎉🎉🎉🎉")
    print("now start again!")