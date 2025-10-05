def title():
    """
        Displays the title of the game and introductory message.
    """
    print("█▀▀░█▀█░█▀▀░█░░░█░░░█▀▄░█▀█░█▀█░█░█\n"
          "▀▀█░█▀▀░█▀▀░█░░░█░░░█▀▄░█░█░█░█░█▀▄\n"
          "▀▀▀░▀░░░▀▀▀░▀▀▀░▀▀▀░▀▀░░▀▀▀░▀▀▀░▀░▀\n")
    print(" While you were going through some boxes,")
    print(" you find an old, dusty book. The word 'SPELL'")
    print(" is inscribed on its cover. There are many spells \n written in it,")
    print(" in a strange language. Can you decipher it?")
    print(" Enter 1: To continue, Enter 0: exit")
    print("\n \n \n")


def page1():
    """
        Displays the instructions for the first page of the book.
    """
    print(" The First ingredient is always one of 4 elements")
    print(" Water, Fire, Earth, Air")
    print(" The last element is always")
    print(" Spirit")
    print(" Enter 1: To turn page. Enter 0: exit")


def page2(correct_spell):
    """
       Displays the spells on the second page of the book,
       and all the spells.
    """
    print()
    if not correct_spell[1]:
        print(" 1. Beauty Potion")
        print("░█ ░░ ██ ░█    ░░ ██ ██ ██ █░    ░░ ░░ █░ ░█    █ █░ ░░ ██ ░░ ░█")
        print("░░ ██ █  ░█    █░  █ ██ ██ ██    ░█ ██ ░█ ░█    █ ░░ ██ █  ██ ██\n")
    if not correct_spell[2]:
        print(" 2. Love Potion")
        print("░█ ░░ ██ ░█    █░ ░░ █░ ░█    █░ █ █    █ █░ ░░ ██ ░░ ░█")
        print("░░ ██ █  ░█    ░░ ██ ░█ ░█    █░ █      █ ░░ ██ █  ██ ██\n")
    if not correct_spell[3]:
        print(" 3. Death Potion")
        print("█░ ░░ ██    █░ █ █      ░█ █░ ██ ░█    █ █░ ░░ ██ ░░ ░█")
        print("█░ ██ █     █░ █      █ ░█ ░█ ██ █░    █ ░░ ██ █  ██ ██\n")
    if not correct_spell[4]:
        print(" 4. Luck Potion")
        print("░░ █░ ░█ ░█ ██    ░█ ░█ █░     ░░ ░░ █░ ░█    █ █░ ░░ ██ ░░ ░█")
        print("░█ █░ ██ ░█ █     ██ ░█ █░     ░█ ██ ░█ ░█    █ ░░ ██ █  ██ ██\n")
    if not correct_spell[5]:
        print(" 5. Good Health Potion")
        print("░█ █░ ██ ░█ █    █ █░ ██ ░█     █░ █ █    █ █░ ░░ ██ ░░ ░█")
        print("░█ █░ █  ██      █ █░  █ ██     █░ █      █ ░░ ██ █  ██ ██\n")
    if not correct_spell[6]:
        print(" 6. Bad Health Potion")
        print("█░ ░░ ██   ░░ ██ ██ ██ █░    █░ ░█ █░ █░ ░█ ██    █ █░ ░░ ██ ░░ ░█")
        print("█░ ██ █    █░  █ ██ ██ ██    ░░ ░█ ░░ ░░ ░█ █     █ ░░ ██ █  ██ ██\n")
    if not correct_spell[7]:
        print(" 7. Dispel Potion")
        print("░█ █░ ██ ░█ █    █ ██ █░ ░█ ██    ░█ ░░ ██ ██    ░█ ██ ██    █ █░ ░░ ██ ░░ ░█")
        print("░█ █░ █  ██        ██ ░█ ░█ ░░    █░ ██  █ ░█    ░█ █░ █░    █ ░░ ██ █  ██ ██\n")
    if not correct_spell[8]:
        print(" 8. Anti Potion")
        print("█ █░ ░░ ██ ░░ ░█    ██ ██ ██    ░█ ██ ░█ █░ ░█ ██    ██ ██ ░█ ██ █░ █░ ██   ░█ ░█ █░ ██")
        print("█ ░░ ██ █  ██ ██    █░ ██ ██    ██ ██ █░ █░ ██ ██    ██ █  ░█ █░ █░ ░█ ██   ██ ░█ █░ █\n")
    print(" Enter the spell number you want to decipher")


def end():
    """
        Displays the end message when all spells are deciphered.
    """
    print(" Congratulations, you deciphered all spells and became a wizard")
    print("          .\n"
          "    /\\   'V'\n"
          "   /__\\   I\n"
          "  //..\\\\  I\n"
          "  \\].`[/  I\n"
          "  /l\\/j\\  (]\n"
          " /. ~~ ,\\/I\n"
          " \\L__j^\\/I\n"
          "  \\/--v}  I\n"
          "  |    |  I\n"
          "  |    |  I\n"
          "  |    l  I\n"
          "_/j  L l\\_! \n")


def main():
    """
        Main game.
    """
    print()
    # Initialize game variables
    loop = True
    room = 'title'
    info = ""
    correct_spell = {
        1: False,
        2: False,
        3: False,
        4: False,
        5: False,
        6: False,
        7: False,
        8: False,
    }

    # Define spell words for each spell number
    spell1_words = ["fire", "blood", "wine", "spirit"]
    spell2_words = ["fire", "pine", "ash", "spirit"]
    spell3_words = ["air", "ash", "venom", "spirit"]
    spell4_words = ["water", "tea", "wine", "spirit"]
    spell5_words = ["earth", "salt", "ash", "spirit"]
    spell6_words = ["air", "blood", "pepper", "spirit"]
    spell7_words = ["earth", "honey", "milk", "egg", "spirit"]
    spell8_words = ["spirit", "goo", "tomato", "oregano", "tear"]

    # Map command numbers to corresponding spell words
    spell_words_mapping = {
        "1": spell1_words,
        "2": spell2_words,
        "3": spell3_words,
        "4": spell4_words,
        "5": spell5_words,
        "6": spell6_words,
        "7": spell7_words,
        "8": spell8_words,
    }
    # Game loop
    while loop:
        all_correct = all(value == True for value in correct_spell.values())
        if all_correct:
            end()
        break_loop = False
        if room == 'title':
            title()
        if room == 'page1':
            page1()
        if room == 'page2':
            page2(correct_spell)
        print(info)
        info = ""
        command = input(" Command: ")
        # Process commands
        if command == "0":
            loop = False
        if command == "1" and room == 'title':
            room = "page1"
        elif command == "1" and room == 'page1':
            room = "page2"
        elif room == 'page2' and command != "0":
            if command in spell_words_mapping:
                # decipher spell
                print(f" Spell {command}: ")
                spell_words = spell_words_mapping[command]
                # compare enter word with the word of the spell
                for i in range(len(spell_words)):
                    spellword = input(f" Enter spell word {i + 1}: ")
                    for index, word in enumerate(spell_words):
                        if i == index:
                            if spellword.lower() == word:
                                if index == 3:
                                    info = " You successfully deciphered the spell " + command
                                    correct_spell[int(command)] = True
                                print(" Correct")
                            elif spellword == "0":
                                loop = False
                                break_loop = True
                                break
                            else:
                                info = " Sorry this is wrong, try again"
                                break_loop = True
                                break
                    if break_loop:
                        break


main()
