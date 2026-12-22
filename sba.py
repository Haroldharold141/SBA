if True:
    import new_file
    from special_mode import special_run
    from classic_mode import classic_run
    from inputYN import InputValidateYN
    print("welcome to the game")
    print("this is Master Mine")
    from PrintTable import print_table
    
    invalid_input = "\033[91m▄▖  ▖▖  ▖ ▘▄   ▄▖  ▄▖  ▄▖  \n▐ ▛▌▌▌▀▌▌ ▌▌▌  ▐ ▛▌▙▌▌▌▐   \n▟▖▌▌▚▘█▌▙▖▌▙▘  ▟▖▌▌▌ ▙▌▐   \
                           \n▄▖▖ ▖▄▖▖▖▄▖  ▄▖▄▖▄▖▄▖▖ ▖   \n▐ ▛▖▌▙▌▌▌▐   ▌▌▌ ▐ ▌▌▛▖▌   \n▟▖▌▝▌▌ ▙▌▐   ▛▌▙▌▟▖▛▌▌▝▌   \033[0m" # this thing can print a big red "invalid input"
    colourblind_mode = False
    colour = True
    while colour:
        colourblind_indicate_input = input("Do you want colour blind mode?(Y/N):")
        if InputValidateYN(colourblind_indicate_input) == "Y":
            colour = False
            colourblind_mode = True
        elif InputValidateYN(colourblind_indicate_input) == "N":
            colour = False
        else:
            print(invalid_input) 
    custom_mode = False
    cus = True
    while cus:
        custom_indicate_input = input("Do you want traditional mastermind?(Y/N):")
        if InputValidateYN(custom_indicate_input) == "Y":
            cus = False
            custom_mode = True
        elif InputValidateYN(custom_indicate_input) == "N":
            cus = False
        else:
            print(invalid_input) 
while custom_mode:
    classic_run(colourblind_mode)
while not custom_mode:
    special_run(colourblind_mode)