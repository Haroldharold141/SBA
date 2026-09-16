if True:
    import new_file
    import random
    print("welcome to the game")
    print("this is Master Mine")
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
    countprint = -1
    guess=[]
    while ha[0]:
        ha = [True]
        print("input your guess now")
        print("eg. R R R R")
        print("where R = red, B = Blue, G = Green")
        guess1 = input().split()
        guess_store_set.append(guess1)
        ha = new_file.start(preset,preB,preG,preR,guess_store_set)
        guess_store_set.append(ha)
        guess.append(guess1)
        countprint+=1
        if guess_store_set[countprint][0]:
            print("NUM|  Guess  |All correct|Half correct")
            for i in range(countprint,-1,-1):
                print(f"{i+1}  |",*guess[i],f"|    {guess_store_set[countprint][1]}      |{guess_store_set[countprint][2]}")
            



    print("🥳🥳🥳🥳🥳🥳🥳you did it🎉🎉🎉🎉🎉🎉🎉")
    print("now start again!")