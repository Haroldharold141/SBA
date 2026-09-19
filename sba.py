from workers import WorkerEntrypoint, Response
import json
import sys
import io

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        if request.method == "OPTIONS":
            return Response("", headers={
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "POST, OPTIONS",
                "Access-Control-Allow-Headers": "Content-Type"
            })

        if "/process-input" in request.url and request.method == "POST":
            body = await request.json()
            user_text = body.get("userInput", "")

            # 1. Setup a text buffer to intercept your print() statements
            old_stdout = sys.stdout
            new_stdout = io.StringIO()
            sys.stdout = new_stdout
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
                    guess1 = input().split()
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
                        print("NUM|  Guess  |All  correct|Half correct")
                        for i in range(countprint,-1,-1):
                            print(f"{i+1}  |",*guess[i],f"|     {guess_store_set2[i][1]}      |      {guess_store_set2[i][2]}")
                print("🥳🥳🥳🥳🥳🥳🥳you did it🎉🎉🎉🎉🎉🎉🎉")
                print("now start again!")
                printed_output = new_stdout.getvalue()
                sys.stdout = old_stdout

                # Package the captured printed text back to the frontend website
                response_data = {"status": "success", "result": printed_output}
                return Response(
                    json.dumps(response_data),
                    headers={
                        "Content-Type": "application/json",
                        "Access-Control-Allow-Origin": "*"
                    }
                )