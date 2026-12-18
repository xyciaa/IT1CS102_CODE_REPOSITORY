#menu
print(' ============================================== ')
name = input(' Enter Name --> ').title()

#colors
PINK = '\033[38;2;219;68;118m' 
RED = '\033[38;2;220;76;76m'
BLUE = '\033[38;2;52;120;214m'
PURPLE = '\033[38;2;142;84;200m' 
RESET = '\033[0m'

print(' Hello',name, '! Lets learn some python!')

while True: 
    ans = input(' Are you ready to learn python? (yes/no) - ' ).lower()

    if ans == 'yes':
        while True:
            print(f' Which python code do you want to learn ? \n \t  ========== {PINK} MAIN MENU {RESET} ========== ') 
            print(' \t\t 1 - print \n \t\t 2 - data types \n \t\t 3 - escape sequence \n \t\t 4 - operations \n \t\t 5 - assignments \n \t\t 6 - EXIT7')
            print(' \t =============================== ')
            choice = int(input(' Enter the number of the python code that you want to learn: '))
    
            if choice == 1:
                while True:
                    print(f' \t  =========== {PINK} PRINT {RESET} ============ ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t =============================== ')
                    pili = int(input(' Choose which one... '))

                    if pili == 1:
                        print(f'================================ {PINK} PRINT {RESET} =================================== ')     
                        print('• Print is a built-in command (or function) that displays text, numbers, or other information on the screen so the user or programmer can see it• Print can display different types of values, such as strings (text inside quotes) and integers (whole numbers without quotes) ')
                        print('• When using print we have to remember these steps: \n \t- First is make sure to type "print" in small letters. \n \t- Second is make sure to use open and close parentheses and not bracket. \n \t- Lastly is make sure to use the same qoutes, either \'\' or \"\"  ')
                        print('=================================================================== ') 
                 

                    elif pili == 2:
                        print(f' --------------------- {PINK} EXAMPLES OF PRINT {RESET} ----------------------- ')
                        print(' To print a string(str) we have to use qoutations, it can be (" ") or (\' \') ')
                        print(" Here's an example: ")
                        print(' INPUT: print(\'Hello World\') \t OUTPUT: Hello World')
                        print('\n  When printing a integer(int) we dont have to use any quotation ')
                        print(" Here's an example: ")
                        print(' INPUT: print(55) \t OUTPUT: 55 ')

                    elif pili== 3:
                        while True:
                            print(' ---------------------------------------------- ')
                            print(' | Now you try it!                            | ')
                            pri = input(' | >>> ').strip()
                            print(' ---------------------------------------------- ')
                 
                            if (pri.startswith('print("') and pri.endswith('")')) or (pri.startswith("print('") and pri.endswith("')")) :
                                user_text = pri[7:-2]
                                print(' Output:')
                                print(f'\t {PINK}{user_text}{RESET}')
                                print(' You did it! Great job printing a string! ')
                                break  

                            elif pri.startswith('print(') and pri.endswith(')') and pri[6:-1].strip().lstrip('-').isdigit():
                                user_num = pri[6:-1].strip()
                                print(' Output:')
                                print(f'\t {BLUE}{user_num}{RESET}')
                                print(' You did it! Great job printing an integer! ')
                                break

                            else:
                                print(f'{RED}Oops! Make sure to type print("your message") with parentheses and make sure to use the same quotes. Try again!{RESET}')

                    else:
                        break

                    con = input('\n Do you wish to continue? yes/no - ').lower()
                    if con == 'yes':
                        continue

                    else:
                        print(' See you next time! ')
                        exit()

            elif choice == 2:
                while True:
                    print(f' \t  =========== {PINK} DATA TYPES {RESET} ============ ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t =============================== ')
                    pili = int(input(' Choose which one... '))         

                    if pili == 1:
                        print(f'================================ {PINK} DATA TYPES {RESET} =================================== ') 
                        print(' There are four types of data: \n 1. String(str) \n 2. INTEGER(int) \n 3. FLOAT(float) \n 4. BOOLEAN(bool) ')
                        print('>>> STRING \n - Text or characters enclosed inside single (' ') or double (" ") quotes, such as "hello" or "123"')
                        print('>>> INTEGER \n - Whole numbers (positive, negative, or zero) without a decimal point and without quotes, such as 10 or -5')
                        print('>>> FLOAT \n - Numbers that contain a decimal point, such as 3.14 or -0.5 ')
                        print('>>> BOOLEAN \n -  Represents one of two logical values: True or False (always written with a capital first letter and no quotes) ')

                    elif pili == 2:
                        print(f'================================ {PINK} EXAMPLE OF DATA TYPES {RESET} ============================== ')
                        print('\t\t -----{PINK} STRING {RESET} -----')
                        print('NOTE: To display the actual value, just remove "type"')
                        print('|CODE:  name = "mimi" #variable  ')
                        print('|\tprint(type(name))')
                        print('|OUTPUT:  <class \'str\'>')

                        print(f'\n\t\t ----- {PINK} INTEGER{RESET} -----')
                        print('NOTE: To display the actual value, just remove "type"')
                        print('|CODE:  age = 18 #variable  ')
                        print('|\tprint(type(age))')
                        print('|OUTPUT:  <class \'int\'>')

                        print(f'\n\t\t ----- {PINK} BOOLEAN {RESET} -----')
                        print('NOTE: To display the actual value, just remove "type"')
                        print('|CODE:  is_student = True #variable  ')
                        print('|\tprint(type(is_student))')
                        print('|OUTPUT:  <class \'bool\'>')

                        print(f'\n\t\t ----- {PINK} FLOAT {RESET} -----')
                        print('NOTE: To display the actual value, just remove "type"')
                        print('|CODE:  price = 99.9 #variable  ')
                        print('|\tprint(type(price))')
                        print('|OUTPUT:  <class \'float\'>')

                    elif pili == 3:
                        while True:
                            print(' ---------------------------------------------- ')
                            print(' | Now you try it! Follow the example format: | ')
                            print(' | Line 1: variable = value (e.g., age = 19)  | ')
                            print(' | Line 2: print(type(variable))              | ')
                            print(' ---------------------------------------------- ')
                            
                            line1 = input(' | >>> ').strip()
                            line2 = input(' | >>> ').strip()
                            print(' ---------------------------------------------- ')

                            if '=' in line1:
                                parts = line1.split('=', 1)
                                var_name = parts[0].strip()
                                val = parts[1].strip()

                                if var_name.isidentifier() and line2 == f'print(type({var_name}))':
                                
                                    if (val.startswith('"') and val.endswith('"') and len(val) >= 2) or (val.startswith("'") and val.endswith("'") and len(val) >= 2):
                                        print(' Output:')
                                        print("\t<class 'str'>")
                                        print(' Great job!You created a String variable!')
                                        break

                                    elif val == 'True' or val == 'False':
                                        print(' Output:')
                                        print("\t<class 'bool'>")
                                        print(' Great job! You created a Boolean variable!')
                                        break

                                    elif val.lstrip('-').isdigit():
                                        print(' Output:')
                                        print("\t<class 'int'>")
                                        print(' Great job! You created an Integer variable!')
                                        break

                                    elif val.count('.') == 1 and val.replace('.', '').lstrip('-').isdigit():
                                        print(' Output:')
                                        print("\t<class 'float'>")
                                        print(' Great job! You created a Float variable!')
                                        break

                                    else:
                                        print(f'{RED}Oops! "{val}" is not a valid data type. Remember quotes for strings or capital True/False.{RESET}')
                                else:
                                    print(f'{RED}Oops! Make sure your second line is exactly: print(type({var_name})){RESET}')
                            else:
                                print(f'{RED}Oops! Line 1 must assign a variable using "=" (example: age = 19). Try again!{RESET}')


                    else:
                        break 

                    con = input('\n Do you wish to continue? yes/no - ').lower()
                    if con == 'yes':
                        continue

                    else:
                        print(' See you next time! ')
                        exit()   
            elif choice == 3:
                while True:
                    print(f' \t  =========== {PINK} ESCAPE SEQUENCE {RESET} ============ ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t =============================== ')
                    pili = int(input(' Choose which one... '))

                    if pili == 1:
                        print(f' \t  =========== {PINK} ESCAPE SEQUENCE {RESET} ============ ')     
                        print('• In Python, an escape sequence is a special character combination starting with a backslash (\\) \n used inside strings to represent characters that are hard to type or would otherwise break your code, like quotes. ')
                        print('• \\n (Newline): Moves the cursor to the next line, starting any text after it on a brand new line.')
                        print('• \\t (Horizontal Tab): Inserts a standard tab space to indent or align text neatly.')
                        print('• \\r (Carriage Return): Moves the cursor back to the beginning of the current line, overwriting existing text from the start.')
                        print('• \\\\ (Backslash): Prints a single literal backslash (\\) character without triggering another escape sequence.')
                        print('• \\b (Backspace): Moves the cursor one character backward, deleting the character immediately before it when printed.')
                        print('=================================================================== ')

                    elif pili == 2:
                        print(f' ===================== {PINK} EXAMPLES OF ESCAPE SEQUENCE {RESET} =====================')
                        print(' ORIGINAL TEXT: \"Just go with the flow, everthing will be okay.\" ')
                        print('\n INPUT: print(\'Just go with the flow, \\n everthing will be okay.\') \n OUTPUT: Just go with the flow, \n everthing will be okay.  # The next phrase moves to the next line')
                        print('\n INPUT: print(\'Just go with the flow, \\t everthing will be okay.\') \n OUTPUT: Just go with the flow, \t everthing will be okay.  # Adds a tab space between the phrases ')
                        print('\n INPUT: print(\'Just go with the flow, \\r everthing will be okay.\') \n OUTPUT: Just go with the flow, \r everthing will be okay. # Moves back to the start and overwrites the first part')
                        print('\n INPUT: print(\'Just go with the flow, \\\\ everthing will be okay.\') \n OUTPUT: Just go with the flow, \\ everthing will be okay. # Prints a single backslash')
                        print('\n INPUT: print(\'Just go with the flow, \\b everthing will be okay.\') \n OUTPUT: Just go with the flow, \b everthing will be okay. # Deletes the space right before it')

                    elif pili == 3:
                        print(f' ===================== {PINK} TRY ESCAPE SEQUENCE {RESET} ===================== ')
                        print(' REMEMBER: \\ is different from / \n Type your text with an escape sequence \n')
                        user_text = input('| INPUT:  ')
                        users_text = user_text.encode('utf-8').decode('unicode_escape')
                        print('| OUTPUT: ', users_text)
                        print('---------------------------------------')

                    else:
                        break 

                    con = input('\n Do you wish to continue? yes/no - ').lower()
                    if con == 'yes':
                        continue

                    else:
                        print(' See you next time! ')
                        exit()

            elif choice == 4:
                while True:
                    print(f' \t  =========== {PINK} OPERATIONS {RESET} ============ ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t =============================== ')
                    pili = int(input(' Choose which one... '))

                    if pili == 1:
                        print('• Operations are actions that process values and variables using special symbols or keywords called operators. \nThey allow a program to perform math calculations, compare values, and make logical decisions.')
                        print('• ARITHMETIC : Performs math calculations \n • (+) Addition : Adds two numbers together  \n • ( - ) Subtraction : Subtracts the right number from the left \n • ( * ) Multiplication : Multiplies two numbers together \n • ( / )Division : Divides the left number by the right and always returns a decimal/float \n • ( // ) Floor Division : Divides and drops the decimal part to return a whole number \n • ( % ) Modulus : Returns only the remainder after division \n • ( * ) Exponentiation : Raises the left number to the power of the right ')
                        print('• RELATIONAL : Compares two values and returns True or False \n • ( == ) Equal to : Checks if two values are equal \n • ( != ) Not equal to : Checks if two values are different \n • ( > ) Greater than : Checks if the left value is larger than the right \n • ( < ) Less than : Checks if the left value is smaller than the right \n • ( >= ) Greater than or equal to : Checks if the left value is larger than or equal to the right \n • ( <= ) Less than or equal to : Checks if the left value is smaller than or equal to the right ')
                       print('ASSIGNMENT : Assigns or updates values stored inside variables \n • ( = ) Simple Assignment : Stores a value into a variable \n • ( += ) Add and Assign : Adds a number to the variable and updates it \n • ( -= ) Subtract and Assign : Subtracts a number from the variable and updates it \n • ( *= ) Multiply and Assign : Multiplies the variable by a number and updates it \n • ( /= ) Divide and Assign : Divides the variable and updates it with a decimal/float \n • ( //= ) Floor Divide and Assign : Divides, drops the decimal, and updates the variable \n • ( %= ) Modulus and Assign : Finds the remainder and updates the variable \n • ( **= ) Exponent and Assign : Raises the variable to a power and updates it ')
                        print('• LOGICAL : Combines or reverses True/False conditions to make decisions \n • ( and ) Logical and : Checks if both conditions are true.\n  • ( or ) Logical OR : Checks if at least one condition is True \n  • ( not ) Logical NOT : Reverses(negates) the truth value of a single condition ')
                        
            elif choice == 5:
                pass

        # elif choice == '2':
        #     pass

        # elif choice == '2':
        #     pass

            else:
                print(f'\t {RED} ERROR {RESET}')
                break


    else:
        print(' Maybe next time! ')
        break
