print("!!WELCOME TO MORSE CODE TRANSLATER!!")

morse = {'A':'.-',
         'B':'-...',
         'C':'-.-.',
         'D':'-..',
         'E':'.',
         'F':'..-.',
         'G':'--.',
         'H':'....',
         'I':'..',
         'J':'.---',
         'K':'-.-',
         'L':'.-..',
         'M':'--',
         'N':'-.',
         'O':'---',
         'P':'.--.',
         'Q':'--.-',
         'R':'.-.',
         'S':'...',
         'T':'-',
         'U':'..-',
         'V':'...-',
         'W':'.--',
         'X':'-..-',
         'Y':'-.--',
         'Z':'--..',
         ' ': '/'}

reverse_morse={}

for key, value in morse.items():
        reverse_morse[value]=key

while True:
    print("1: Morse to text translation")
    print("2: Text to Morse translation")
    print("3: Exit")


    options= int(input("enter the operation you want to do: "))


    if (options in [1,2,3]):
        if options == 1:
            code=input("Enter the Morse code: ")
            letters= code.split()
            for symbols in letters:
                 print(reverse_morse[symbols], end="")
            print()
            print()

        elif options==2:
             code=input("Enter the text you want to translate: ").upper()
             for symbol in code:
                  print(morse[symbol], end="")
             print()
             print()

        elif options == 3:
             print("CLOSING THE PROGRAM")
             break

    else:
         print("!!NOT IN OPTIONS!!")
         print()
            