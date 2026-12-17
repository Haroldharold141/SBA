def start(preset,preB,preG,preR,guess_store_set) :
    guess1 = guess_store_set[-1]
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
        return [False,allcorrect,halfcorrect]
    else:
        print("try again")
        print(f"all correct(correct colour and position) ={allcorrect} \nhalf correct(correct colour in wrong position) = {halfcorrect}")
        return [True,allcorrect,halfcorrect]