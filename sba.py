if True:
    import new_file
    import random
    from classic_mode import classic_run
    print("welcome to the game")
    print("this is Master Mine")
    from PrintTable import print_table
    custom_mode = False

    cus = True
    while cus:
        custom_indicate_input = input("Do you want traditional mastermind?(Y/N):")
        if custom_indicate_input == "Y":
            cus = False
        elif custom_indicate_input == "N":
            cus = False
            custom_mode = True
            print("Game over")
        else:
            print("wrong input") 
while not custom_mode:
    classic_run()