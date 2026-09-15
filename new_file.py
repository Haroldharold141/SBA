def start() :
    import random
    preset = []
    for i in range(4):
        #1=Red,2=Green,3=Blue
        preset.append(random.randint(1,3))
    preR = 0
    preB = 0
    preG = 0

    for i in range(len(preset)):
        if preset[i] == 1:
            preR += 1
        elif preset[i] == 3:
            preB += 1
        elif preset[i] == 2:
            preG += 1
    print("input your guess now")
    print("eg. R R R R")
    print("where R = red, B = Blue, G = Green")
    guess1 = input().split()
    countR = 0
    countB = 0
    countG = 0
    allcorrect = 0
    halfcorrect = 0
    for i in range(len(guess1)):
        if guess1[i] == "R":
            guess1[i] = 1
            countR += 1
        elif guess1[i] == "B":
            guess1[i] = 3
            countB += 1
        elif guess1[i] == "G":
            guess1[i] = 2
            countG += 1
        if guess1[i] == preset[i]:
            allcorrect += 1
    if countB < preB:
        halfcorrect += countB
    else:
        halfcorrect += preB
    if countG < preG:
        halfcorrect += countG
    else:
        halfcorrect += preG
    if countR < preR:
        halfcorrect += countR
    else:
        halfcorrect += preR
    halfcorrect -= allcorrect
    if guess1 == preset:
        return False
    else:
        print("try again")
        print(f"all correct ={allcorrect} half correct = {halfcorrect}")
        return True