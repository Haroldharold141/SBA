import json

async def on_fetch(request, env):
    if "/process-input" in request.url and request.method == "POST":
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
            guess_store_set2 = []
            countprint = -1
            guess=[]
            while ha[0]:
                ha = [True]
                print("input your guess now")
                print("eg. R R R R")
                print("where R = red, B = Blue, G = Green")

                body1 = await request.json()
                guess1 = body1.get("userInput", "")
                guessprint = guess1.copy()
                guess_store_set.append(guess1)
                ha = new_file.start(preset,preB,preG,preR,guess_store_set)
                guess_store_set2.append(ha)
                for i in range(len(guessprint)):
                    if guessprint[i] == "R":
                        guessprint[i] = "\033[31mR\033[0m"
                    elif guessprint[i] == "B":
                        guessprint[i] = "\033[34mB\033[0m"
                    elif guessprint[i] == "G":
                        guessprint[i] = "\033[32mG\033[0m"
                guess.append(guessprint)
                countprint+=1
                if guess_store_set2[countprint][0]:
                    printweb = [("NUM|  Guess  |All  correct|Half correct")]

                    for i in range(countprint,-1,-1):
                        printweb.append(f"{i+1}  |",*guess[i],f"|     {guess_store_set2[i][1]}      |      {guess_store_set2[i][2]}")
                    response_data = {"status": "success", "result": printweb}
                    return Response.new(
                    json.dumps(response_data),
                    headers={
                    "Content-Type": "application/json",
                    "Access-Control-Allow-Origin": "*"
                }
            )
            print("🥳🥳🥳🥳🥳🥳🥳you did it🎉🎉🎉🎉🎉🎉🎉")
            print("now start again!")
    if request.method == "OPTIONS":
        return Response.new("", headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "POST, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type"
        })
