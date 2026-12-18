if True:
    import new_file
    from special_mode import special_run
    from classic_mode import classic_run
    from inputYN import InputValidateYN
    print("welcome to the game")
    print("this is Master Mine")
    from PrintTable import print_table
    custom_mode = False

    cus = True
    while cus:
        custom_indicate_input = input("Do you want traditional mastermind?(Y/N):")
        if InputValidateYN(custom_indicate_input) == "Y":
            cus = False
            RPS_indicate = input("Do you want rock paper scissors ingame?(Y/N):")
        elif InputValidateYN(custom_indicate_input) == "N":
            cus = False
            custom_mode = True
            print("Game over")
        else:
            print("wrong input") 
while not custom_mode:
    classic_run()
while custom_mode:
    special_run(1)