import io
import contextlib

name = input(' Enter Name --> ').title()
#colors
PINK = '\033[38;2;219;68;118m' 
RED = '\033[38;2;220;76;76m'
BLUE = '\033[38;2;52;120;214m'
PURPLE = '\033[38;2;142;84;200m' 
RESET = '\033[0m'

print('--------------------------------------------------------------')
print('| Hello',name, ', Welcome to my menu! Lets learn python together!|')
print('--------------------------------------------------------------')

while True: 
    ans = input(' Are you ready to learn python? (yes/no) - ' ).lower()

    if ans == 'yes':
        while True:
            print(f'\n Which python code do you want to learn ? \n \t  ========== {PINK} MAIN MENU {RESET} ========== ') 
            print(' \t\t 1 - Print \n \t\t 2 - Variable and Data Types \n \t\t 3 - Escape sequence \n \t\t 4 - Operations \n \t\t 5 - Conditional \n \t\t 6 - Loop \n \t\t 7 - List \n \t\t 8 - Function \n \t\t 0 - EXIT ')
            print(' \t ================================== ')
            choice = int(input(f' {PURPLE}Enter the number of the python code that you want to learn:{RESET}'))
    
            if choice == 1:
                while True:
                    print(f' \t  ============ {PINK} PRINT {RESET} ============= ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t ================================== ')
                    pili = int(input(f' {PURPLE}Pick an option:{RESET}'))

                    if pili == 1:
                        print(f'======================================== {PINK} PRINT DEFINITION {RESET} ======================================= ')     
                        print('• Print is a built-in command (or function) that displays text, numbers, or other information \n on the screen so the user or programmer can see it• Print can display different types of values, \nsuch as strings (text inside quotes) and integers (whole numbers without quotes) ')
                        print('• When using print we have to remember these steps: \n - First is make sure to type "print" in small letters. \n - Second is make sure to use open and close parentheses and not bracket. \n - Lastly is make sure to use the same qoutes, either \'\' or \"\"  ')
                        print('============================================================================================================ ') 
                 
                    elif pili == 2:
                        print(f'======================================== {PINK} EXAMPLE OF PRINT {RESET} =======================================')
                        print(' To print a string(str) we have to use qoutations, it can be (" ") or (\' \') ')
                        print(" Here's an example: ")
                        print('\t INPUT: print(\'Hello World\') \t OUTPUT: Hello World')
                        print('\n When printing a integer(int) we dont have to use any quotation ')
                        print(" Here's an example: ")
                        print('\t INPUT: print(55) \t OUTPUT: 55 ')
                        print('============================================================================================================ ') 
                    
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
                                print(f'{BLUE}You did it! Great job printing a string!{RESET} ')
                                break  

                            elif pri.startswith('print(') and pri.endswith(')') and pri[6:-1].strip().lstrip('-').isdigit():
                                user_num = pri[6:-1].strip()
                                print(' Output:')
                                print(f'\t {BLUE}{user_num}{RESET}')
                                print(f'{BLUE} You did it! Great job printing an integer!{RESET} ')
                                break

                            else:
                                print(f'{RED}Oops! Make sure to type print("your message") with parentheses and make sure to use the same quotes. Try again!{RESET}')
                    else:
                        break

                    con = input(f'{PURPLE}\n Do you wish to continue? yes/no -{RESET} ').lower()
                    if con == 'yes':
                        continue
                    else:
                        print(f' \t --- Thankyou for using my menu! cia(see you) next time! --- ')
                        exit()

            elif choice == 2:
                while True:
                    print('• VARIABLE : A named container or label used to store data values in memory so they can be used, updated, or referenced later in a program.\n')
                    print(f' \t  =========== {PINK} DATA TYPES {RESET} ============ ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t ====================================== ')
                    pili = int(input(f'{PURPLE}Pick an option: {RESET}'))         

                    if pili == 1:
                        print(f'===================================== {PINK} DATA TYPES DEFINITION {RESET} ===================================== ') 
                        print('• a classification that tells the program what kind of value a piece of data is and what operations you can perform on it. \nThere are four types of data:')
                        print('>>> STRING \n - Text or characters enclosed inside single (' ') or double (" ") quotes, such as "hello" or "123"')
                        print('>>> INTEGER \n - Whole numbers (positive, negative, or zero) without a decimal point and without quotes, such as 10 or -5')
                        print('>>> FLOAT \n - Numbers that contain a decimal point, such as 3.14 or -0.5 ')
                        print('>>> BOOLEAN \n -  Represents one of two logical values: True or False (always written with a capital first letter and no quotes) ')
                        print('================================================================================================================= ') 
                    
                    elif pili == 2:
                        print(f'===================================== {PINK} EXAMPLE OF DATA TYPES {RESET} ===================================== ')
                        print(f'\n\t\t ------{PINK} STRING {RESET} ------')
                        print('NOTE: To display the actual value, just remove "type"')
                        print('|CODE:  name = "mimi" #variable  ')
                        print('|\tprint(type(name))')
                        print('|OUTPUT:  <class \'str\'>')

                        print(f'\n\t\t ------ {PINK} INTEGER{RESET} ------')
                        print('NOTE: To display the actual value, just remove "type"')
                        print('|CODE:  age = 18 #variable  ')
                        print('|\tprint(type(age))')
                        print('|OUTPUT:  <class \'int\'>')

                        print(f'\n\t\t ------ {PINK} BOOLEAN {RESET} ------')
                        print('NOTE: To display the actual value, just remove "type"')
                        print('|CODE:  is_student = True #variable  ')
                        print('|\tprint(type(is_student))')
                        print('|OUTPUT:  <class \'bool\'>')

                        print(f'\n\t\t ------ {PINK} FLOAT {RESET} ------')
                        print('NOTE: To display the actual value, just remove "type"')
                        print('|CODE:  price = 99.9 #variable  ')
                        print('|\tprint(type(price))')
                        print('|OUTPUT:  <class \'float\'>')
                        print('================================================================================================================= ') 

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
                                        print(f'{BLUE}Great job!You created a String variable!{RESET}')
                                        break

                                    elif val == 'True' or val == 'False':
                                        print(' Output:')
                                        print("\t<class 'bool'>")
                                        print(f'{BLUE} Great job! You created a Boolean variable!{RESET}')
                                        break

                                    elif val.lstrip('-').isdigit():
                                        print(' Output:')
                                        print("\t<class 'int'>")
                                        print(f'{BLUE}Great job! You created an Integer variable!{RESET}')
                                        break

                                    elif val.count('.') == 1 and val.replace('.', '').lstrip('-').isdigit():
                                        print(' Output:')
                                        print("\t<class 'float'>")
                                        print(f'{BLUE}Great job! You created a Float variable!{RESET}')
                                        break
                                    else:
                                        print(f'{RED}Oops! "{val}" is not a valid data type. Remember quotes for strings or capital True/False.{RESET}')
                                else:
                                    print(f'{RED}Oops! Make sure your second line is exactly: print(type({var_name})){RESET}')
                            else:
                                print(f'{RED}Oops! Line 1 must assign a variable using "=" (example: age = 19). Try again!{RESET}')
                    else:
                        break 
                    con = input(f'{PURPLE}\n Do you wish to continue? yes/no - {RESET}').lower()
                    if con == 'yes':
                        continue
                    else:
                        print(f' \t --- Thankyou for using my menu! cia(see you) next time! --- ')
                        exit()

            elif choice == 3:
                while True:
                    print(f' \t  =========== {PINK} ESCAPE SEQUENCE {RESET} ============ ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t =========================================== ')
                    pili = int(input(f'{PURPLE}Pick an option: {RESET}'))

                    if pili == 1:
                        print(f'=================================== {PINK} ESCAPE SEQUENCE DEFINITION {RESET} =================================== ')     
                        print('• In Python, an escape sequence is a special character combination starting with a backslash (\\) \n used inside strings to represent characters that are hard to type or would otherwise break your code, like quotes. ')
                        print('• \\n (Newline): Moves the cursor to the next line, starting any text after it on a brand new line.')
                        print('• \\t (Horizontal Tab): Inserts a standard tab space to indent or align text neatly.')
                        print('• \\r (Carriage Return): Moves the cursor back to the beginning of the current line, overwriting existing text from the start.')
                        print('• \\\\ (Backslash): Prints a single literal backslash (\\) character without triggering another escape sequence.')
                        print('• \\b (Backspace): Moves the cursor one character backward, deleting the character immediately before it when printed.')
                        print('================================================================================================================= ') 

                    elif pili == 2:
                        print(f' ================================ {PINK} EXAMPLES OF ESCAPE SEQUENCE {RESET} ================================')
                        print(' ORIGINAL TEXT: \"Just go with the flow, everthing will be okay.\" ')
                        print('\n INPUT: print(\'Just go with the flow, \\n everthing will be okay.\') \n OUTPUT: Just go with the flow, \n everthing will be okay.  # The next phrase moves to the next line')
                        print('\n INPUT: print(\'Just go with the flow, \\t everthing will be okay.\') \n OUTPUT: Just go with the flow, \t everthing will be okay.  # Adds a tab space between the phrases ')
                        print('\n INPUT: print(\'Just go with the flow, \\r everthing will be okay.\') \n OUTPUT: Just go with the flow, \r everthing will be okay. # Moves back to the start and overwrites the first part')
                        print('\n INPUT: print(\'Just go with the flow, \\\\ everthing will be okay.\') \n OUTPUT: Just go with the flow, \\ everthing will be okay. # Prints a single backslash')
                        print('\n INPUT: print(\'Just go with the flow, \\b everthing will be okay.\') \n OUTPUT: Just go with the flow, \b everthing will be okay. # Deletes the space right before it')
                        print('================================================================================================================= ') 
                    
                    elif pili == 3:
                        print(f' ================================== {PINK} TRY ESCAPE SEQUENCE {RESET} ==================================')
                        print('---------------------------------------')
                        print(' REMEMBER: \\ is different from / \n Type your text with an escape sequence \n')
                        user_text = input('| INPUT:  ')
                        users_text = user_text.encode('utf-8').decode('unicode_escape')
                        print('| OUTPUT: ', users_text)
                        print(f'{BLUE}Great job!{RESET}')
                        print('---------------------------------------')
                    else:
                        break 
                    con = input(f'{PURPLE}\n Do you wish to continue? yes/no - {RESET}').lower()
                    if con == 'yes':
                        continue
                    else:
                        print(f' \t --- Thankyou for using my menu! cia(see you) next time! --- ')
                        exit()

            elif choice == 4:
                while True:
                    print(f' \t  =========== {PINK} OPERATIONS {RESET} ============ ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t ====================================== ')
                    pili = int(input(f'{PURPLE}Pick an option: {RESET}'))

                    if pili == 1:
                        print(f' \t =================================== {PINK} OPERATIONS DEFINITION {RESET} =================================== ')
                        print('• Operations are actions that process values and variables using special symbols or keywords called operators. \nThey allow a program to perform math calculations, compare values, and make logical decisions.')
                        print('\n• ARITHMETIC : Performs math calculations \n • (+) Addition : Adds two numbers together  \n • ( - ) Subtraction : Subtracts the right number from the left \n • ( * ) Multiplication : Multiplies two numbers together \n • ( / )Division : Divides the left number by the right and always returns a decimal/float \n • ( // ) Floor Division : Divides and drops the decimal part to return a whole number \n • ( % ) Modulus : Returns only the remainder after division \n • ( ** ) Exponentiation : Raises the left number to the power of the right ')
                        print('\n• RELATIONAL : Compares two values and returns True or False \n • ( == ) Equal to : Checks if two values are equal \n • ( != ) Not equal to : Checks if two values are different \n • ( > ) Greater than : Checks if the left value is larger than the right \n • ( < ) Less than : Checks if the left value is smaller than the right \n • ( >= ) Greater than or equal to : Checks if the left value is larger than or equal to the right \n • ( <= ) Less than or equal to : Checks if the left value is smaller than or equal to the right ')
                        print('\n• ASSIGNMENT : Assigns or updates values stored inside variables \n • ( = ) Simple Assignment : Stores a value into a variable \n • ( += ) Add and Assign : Adds a number to the variable and updates it \n • ( -= ) Subtract and Assign : Subtracts a number from the variable and updates it \n • ( *= ) Multiply and Assign : Multiplies the variable by a number and updates it \n • ( /= ) Divide and Assign : Divides the variable and updates it with a decimal/float \n • ( //= ) Floor Divide and Assign : Divides, drops the decimal, and updates the variable \n • ( %= ) Modulus and Assign : Finds the remainder and updates the variable \n • ( **= ) Exponent and Assign : Raises the variable to a power and updates it ')
                        print('\n• LOGICAL : Combines or reverses True/False conditions to make decisions \n • ( and ) Logical and : Checks if both conditions are true.\n • ( or ) Logical OR : Checks if at least one condition is True \n • ( not ) Logical NOT : Reverses(negates) the truth value of a single condition ')
                        print('================================================================================================================= ') 
                    
                    elif pili == 2:
                        print(f'====================================={PINK} OPERATIONS EXAMPLES {RESET} ===================================== ')
                        print(f'\n\t\t ------ {PINK} ARITHMETIC {RESET} ------')
                        print(' VARIABLE: \n a = 10 \n b = 3')
                        print(' • Addition: 10 + 3  -->  13 \n • Subtraction: 10 - 3  -->  7 \n • Multiplication: 10 * 3  -->  30 \n • Division: 10 / 3  -->  3.3333333333333335 \n • Floor Division: 10 // 3  -->  3 \n • Modulus: 10 % 3  -->  1 \n • Exponentiation: 10 ** 3  -->  1000\n ')
                        
                        print(f'\n\t\t ------ {PINK} RELATIONAL {RESET} ------')
                        print(' VARIABLE: \n x = 5 \n y = 8 ')
                        print(' • Equal to: 5 == 8  -->  False \n • Not equal to: 5 != 8  -->  True \n • Greater than: 5 > 8  -->  False \n • Less than: 5 < 8  -->  True \n • Greater than or equal to: 5 >= 5  -->  True \n • Less than or equal to: 8 <= 5  -->  False\n')

                        print(f'\n\t\t ------ {PINK} ASSIGNMENT {RESET} ------')
                        print(' VARIABLE : \n grade = 80 ')
                        print(' • Simple Assignment: grade = 90  -->  grade becomes 90 \n • Add and Assign: grade += 5  -->  grade becomes 95 \n • ( -= ) Subtract and Assign: grade -= 3  -->  grade becomes 92 \n • Multiply and Assign: grade *= 2  -->  grade becomes 184 \n • Divide and Assign: grade /= 2  -->  grade becomes 92.0 \n • Floor Divide and Assign: grade //= 10  -->  grade becomes 9.0 \n • Modulus and Assign: grade %= 4  -->  grade becomes 1.0 \n • Exponent and Assign: grade **= 3  -->  grade becomes 1.0\n')

                        print(f'\n\t\t ------ {PINK} LOGICAL {RESET} ------')
                        print(' VARIABLE : \n age = 20 \n has_id = True ')
                        print(' • Logical AND: (age >= 18) and has_id  -->  True \n • Logical OR: (age < 18) or has_id  -->  True \n • Logical NOT: not has_id  -->  False')
                        print('================================================================================================================ ') 
                    
                    elif pili == 3:
                        while True:
                            print(f'\t ============  {PINK} TRY OPERATIONS {RESET} ============  ')
                            print(' \t\t 1 - ARITHMETIC \n \t\t 2 - RELATIONAL \n \t\t 3 - ASSIGNMENT \n \t\t 4 - LOGICAL \n \t\t 5 - BACK')
                            print(' \t ===================================== ')
                            hmm = int(input(f'{PURPLE} Which one do you want to try? {RESET}'))

                            if hmm == 1: 
                                print(f'-------------------- {PINK} TRY ARITHMETIC {RESET} -------------------- ' )
                                a = float(input('| Enter first number (a): '))
                                b = float(input('| Enter second number (b): '))
                                print(f'| Addition ({a} + {b})       --> {a + b}')
                                print(f'| Subtraction ({a} - {b})    --> {a - b}')
                                print(f'| Multiplication ({a} * {b}) --> {a * b}')
                                print(f'| Exponentiation ({a} ** {b})--> {a ** b}')
                                if b != 0:
                                    print(f'| Division ({a} / {b})       --> {a / b}')
                                    print(f'| Floor Division ({a} // {b})--> {a // b}')
                                    print(f'| Modulus ({a} % {b})        --> {a % b}')
                                    print(f'{BLUE}Great job!{RESET}')
                                    print('---------------------------------------------------------- ')
                                else:
                                    print(f' {RED} • Division, Floor Division, Modulus --> Cannot divide by zero! {RESET}')

                            elif hmm == 2: 
                                print(f'-------------------- {PINK} TRY RELATIONAL {RESET} -------------------- ')
                                x = float(input('| Enter first number (x): '))
                                y = float(input('| Enter second number (y): '))
                                print(f'| Equal to ({x} == {y})                 --> {x == y}')
                                print(f'| Not equal to ({x} != {y})             --> {x != y}')
                                print(f'| Greater than ({x} > {y})              --> {x > y}')
                                print(f'| Less than ({x} < {y})                 --> {x < y}')
                                print(f'| Greater than or equal to ({x} >= {y}) --> {x >= y}')
                                print(f'| Less than or equal to ({x} <= {y})    --> {x <= y}')
                                print(f'{BLUE}Great job!{RESET}')
                                print('---------------------------------------------------------- ')

                            elif hmm == 3: 
                                print(f'-------------------- {PINK} TRY ASSIGNMENT {RESET} -------------------- ')
                                grade = float(input('| Enter starting grade: '))
                                num = float(input('| Enter number to apply to grade: '))
                                g = grade
                                g += num
                                print(f'| grade += {num}  --> {g}')
                                
                                g = grade
                                g -= num
                                print(f'| grade -= {num}  --> {g}')
                                
                                g = grade
                                g *= num
                                print(f'| grade *= {num}  --> {g}')
                                
                                g = grade
                                g **= num
                                print(f'| grade **= {num} --> {g}')
                                
                                if num != 0:
                                    g = grade
                                    g /= num
                                    print(f'| grade /= {num}  --> {g}')
                                    
                                    g = grade
                                    g //= num
                                    print(f'| grade //= {num} --> {g}')
                                    
                                    g = grade
                                    g %= num
                                    print(f'| grade %= {num}  --> {g}')
                                    print(f'{BLUE}Great job!{RESET}')
                                    print('---------------------------------------------------------- ')
                                else:
                                    print(f' {RED} • /=, //=, %= --> Cannot divide by zero! {RESET}')

                            elif hmm == 4: 
                                print(f'-------------------- {PINK} TRY LOGICAL {RESET} --------------------')
                                age = int(input('| Enter age (e.g. 20): '))
                                has_id_input = input('| Has ID? (yes/no): ').lower()
                                has_id = (has_id_input == 'yes')
                                
                                print(f'|• age >= 18 is {age >= 18} | has_id is {has_id}')
                                print(f'| Logical AND ((age >= 18) and has_id) --> {(age >= 18) and has_id}')
                                print(f'| Logical OR  ((age >= 18) or has_id)  --> {(age >= 18) or has_id}')
                                print(f'| Logical NOT (not has_id)             --> {not has_id}')
                                print(f'{BLUE}Great job!{RESET}')
                                print('---------------------------------------------------------- ')
                            else:
                                break
                    else:
                        break
                    con = input(f'{PURPLE}\n Do you wish to continue? yes/no - {RESET}').lower()
                    if con == 'yes':
                        continue
                    else:
                        print(f' \t --- Thankyou for using my menu! cia(see you) next time! --- ')
                        exit()   
                        
            elif choice == 5:
                while True:
                    print(f' \t  =========== {PINK} CONDITIONAL {RESET} ============ ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t ================================== ')
                    print(f'{PURPLE} Pick an option: {RESET}', end='')
                    pili = int(input())

                    if pili == 1:
                        print(f'======================================== {PINK} CONDITIONAL DEFINITION {RESET} ======================================= ')
                        print('• Conditional statements allow a program to make decisions and run different blocks of code depending on whether a condition is True or False.')
                        print('\n• ( if ) Statement : Runs a block of code only if its condition is True.')
                        print('• ( elif ) Else If : Checks a new condition if the previous (if) or (elif) condition was False.')
                        print('• ( else ) Statement : Acts as a catch-all and runs when all previous conditions are False.')
                        print('================================================================================================================= ') 
                    
                    elif pili == 2:
                        print(f'======================================== {PINK} CONDITIONAL EXAMPLES {RESET} ========================================')
                        print(' VARIABLE : \n grade = 85\n')
                        print(' CODE :')
                        print(' if grade >= 90:')
                        print('     print("Excellent!")')
                        print(' elif grade >= 75:')
                        print('     print("Passed!")')
                        print(' else:')
                        print('     print("Failed!")\n')
                        print(' OUTPUT : \n Passed!  # Because 85 is not >= 90, Python moves to elif and finds 85 >= 75 is True')
                        print('=================================================================================================================') 
                    
                    elif pili == 3:
                        while True:
                            print(f'======================================== {PINK} TRY CONDITIONAL {RESET} ========================================')
                            print(' NOTE:')
                            print(' (Indent using spaces, and press Enter on a blank line to run)\n')
                            print(' Here is an example of what you can type:\n   age = 18')
                            print('   if age >= 18:')
                            print('       print("You are an adult!")')
                            print('   else:')
                            print('       print("You are a minor!")')
                            print('   (Then press Enter on an empty line to run)\n')

                            lines = []
                            print('-------------------------')
                            while True:
                                line = input('| >>> ')
                                if line.strip() == '':
                                    break
                                lines.append(line)

                            if not lines:
                                print(f'{RED} You didn\'t type any code! Make sure to type your code before pressing Enter.{RESET}')
                                continue

                            user_code = '\n'.join(lines)
                            output_buffer = io.StringIO()

                            print('\n| OUTPUT:')
                            print('-------------------------')
                            print(f'{BLUE}Great job!{RESET}')
                            try:
                                with contextlib.redirect_stdout(output_buffer):
                                    exec(user_code, {})
                                result = output_buffer.getvalue()
                                if result:
                                    print(result, end='')
                                else:
                                    print(' (Code ran successfully, but nothing was printed!)')
                            except Exception as e:
                                print(f'{RED} Error in your code: {e}{RESET}')

                            again = input(f'\n{PURPLE} Do you want to try coding another conditional? (yes/no): {RESET}').lower()
                            if again != 'yes':
                                break
                    else:
                        break               
                    con = input(f'{PURPLE}\n Do you wish to continue? yes/no - {RESET}').lower()
                    if con == 'yes':
                        continue
                    else:
                        print(f' \t --- Thankyou for using my menu! cia(see you) next time! --- ')
                        exit()
                        
            elif choice == 6:
                while True:
                    print(f' \t =========== {PINK} LOOPS {RESET} =========== ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t ================================== ')
                    pili = int(input(f'{PURPLE}Pick an option: {RESET}'))

                    if pili == 1:
                        print(f'================================ {PINK} LOOP DEFINITION {RESET} ================================')
                        print('• a control structure that repeats a block of code multiple times as long as a condition is met or while moving through a sequence of items.')
                        print('Types of Loop: \n>>> for loop: Repeats a block of code a set number of times—most often by stepping through each item in a list, string, or range() of numbers. \n>>> while loop: Repeats a block of code as long as a condition stays True, stopping once that condition becomes False.')
                        print('\nLoop Control statements - Lets you change the normal flow of a for or while loop while it\'s running: \n>>> continue: skips the remaining lines in the current pass and moves on to the next cycle of the loop. \n>>> break: stops the loop completely and jumps out of it.')
                        print('=================================================================================================================') 
                    
                    elif pili == 2:
                        print(f'================================ {PINK} LOOP EXAMPLES {RESET} ================================')
                        print(f'\n\t\t ------ {PINK} FOR LOOP (Nested Loop) {RESET} ------')
                        print(' CODE :')
                        print(' for x in range(1, 6):')
                        print('     for y in range(1, x + 1):')
                        print('         print("*", end = " ")')
                        print('     print(" - wonderhoii")\n')
                        print(' OUTPUT :')
                        print(' *  - wonderhoii')
                        print(' * *  - wonderhoii')
                        print(' * * *  - wonderhoii')
                        print(' * * * *  - wonderhoii')
                        print(' * * * * *  - wonderhoii\n')

                        print(f'\n\t\t ------ {PINK} WHILE LOOP (Login System) {RESET} ------')
                        print(' NOTE: getpass() hides your password as you type so no one can see it on screen.')
                        print(' CODE :')
                        print(' from getpass import getpass')
                        print(' u = "cia"')
                        print(' p = "ani123"')
                        print(' isLogin = False\n')
                        print(' while isLogin == False:')
                        print('     user = input("ENTER USERNAME --->")')
                        print('     pass = getpass("ENTER PASSWORD --->")')
                        print('     if user == u and pass == p:')
                        print('         print("LOGIN SUCCESSFULLY!")')
                        print('         isLogin = True')
                        print('     else:')
                        print('         print("LOGIN DENIED ")')
                        print('         isLogin = False\n')
                        print(' OUTPUT :')
                        print(' ENTER USERNAME ---> cia')
                        print(' ENTER PASSWORD --->          # The password stays invisible while typing')
                        print(' LOGIN SUCCESSFULLY!')

                        print(f'\n\t\t ------ {PINK} LOOP CONTROL (break & continue) {RESET} ------')
                        print(' CODE :')
                        print(' for x in range(1, 6):')
                        print('     if x == 3:')
                        print('         continue  # Skips 3')
                        print('     if x == 5:')
                        print('         break     # Stops the loop at 5')
                        print('     print(x)\n')
                        print(' OUTPUT :')
                        print(' 1')
                        print(' 2')
                        print(' 4')
                        print('=================================================================================================================') 
                    
                    elif pili == 3:
                        while True:
                            print(f'================================ {PINK} TRY LOOP {RESET} ================================')
                            print(' Write your own Python for or while loop below!')
                            print(' (Indent using spaces, and press Enter on a blank line to run)\n')

                            print(' NOTE - Here is an example of what you can type:')
                            print('   for i in range(1, 4):')
                            print('       print("Count:", i)')
                            print('   (Then press Enter on an empty line to run)\n')

                            lines = []
                            print('-----------------------------')
                            while True:
                                line = input('| >>> ')
                                if line.strip() == '':
                                    break
                                if line.startswith('>>> '):
                                    line = line[4:]
                                lines.append(line)

                            if not lines:
                                print(f'{RED} You didn\'t type any code! Make sure to type your code before pressing Enter.{RESET}')
                                continue

                            user_code = '\n'.join(lines)
                            output_buffer = io.StringIO()

                            print('\n| OUTPUT:')
                            try:
                                with contextlib.redirect_stdout(output_buffer):
                                    exec(user_code, {})
                                result = output_buffer.getvalue()
                                if result:
                                    print(result, end='')
                                    print(f'{BLUE}Great job!{RESET}')
                                    print('-----------------------------')
                                else:
                                    print(' (Code ran successfully, but nothing was printed!)')
                            except Exception as e:
                                print(f'{RED} Error in your code: {e}{RESET}')

                            again = input('\n Do you want to try coding another loop? (yes/no): ').lower()
                            if again != 'yes':
                                break
                    else:
                        break
                    con = input(f'{PURPLE}\n Do you wish to continue? yes/no - {RESET}').lower()
                    if con == 'yes':
                        continue
                    else:
                        print(f' \t --- Thankyou for using my menu! cia(see you) next time! --- ')
                        exit()

            elif choice == 7:
                while True:
                    print(f' \t =========== {PINK} LIST {RESET} =========== ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t ================================== ')
                    pili = int(input(f'{PURPLE}Pick an option: {RESET}'))

                    if pili == 1:
                        print(f'===================================== {PINK} LIST DEFINITION {RESET} ===================================== ')
                        print('• A list is a built-in collection used to store multiple items in a single variable.')
                        print('• Lists are written inside square brackets [ ] with items separated by commas.')
                        print(' >>> Ordered : Items keep a set position and are accessed using an index starting at 0.')
                        print(' >>> Changeable (Mutable) : You can add, update, or remove items after creating the list.')
                        print(' >>> Flexible : A list allows duplicate values and can hold mixed data types (strings, integers, floats, booleans).\n')
                        print(' \t ---------- LIST METHODS ----------')
                        print('• append(item)         : Adds a new item to the very end of the list.')
                        print('• insert(index, item)  : Inserts a new item at a specific index position.')
                        print('• remove(item)         : Deletes the first matching value from the list.')
                        print('• pop(index)           : Removes and returns the item at a given index (removes the last item if empty).')
                        print('• clear()              : Empties all items from the list.')
                        print('• sort()               : Arranges the list items in ascending order.')
                        print('=========================================================================================================== ')

                    elif pili == 2:
                        print(f'===================================== {PINK} LIST EXAMPLES {RESET} =====================================')
                        print('fruits = ["apple", "banana", "cherry"]')
                        print('print(fruits)      # Output: [\'apple\', \'banana\', \'cherry\']')
                        print('print(fruits[0])   # Output: apple (first item)\n')

                        print('# Changing and adding items:')
                        print('fruits[1] = "mango"')
                        print('fruits.append("orange")')
                        print('print(fruits)      # Output: [\'apple\', \'mango\', \'cherry\', \'orange\']\n')

                        print('# Removing an item:')
                        print('fruits.remove("apple")')
                        print('print(fruits)      # Output: [\'mango\', \'cherry\', \'orange\']')
                        print('=========================================================================================================== ')

                    elif pili == 3:
                        while True:
                            print(f'================================ {PINK} TRY LIST {RESET} ================================')
                            print(' NOTE:')
                            print(' Indent using spaces, and press Enter on a blank line to run\n')
                            print(' Here is an example of what you can type:')
                            print('   fruits = ["apple", "banana"]')
                            print('   fruits.append("mango")')
                            print('   print(fruits)')

                            lines = []
                            print('-----------------------------')
                            while True:
                                line = input('| >>> ')
                                if line.strip() == '':
                                    break
                                if line.startswith('>>> '):
                                    line = line[4:]
                                lines.append(line)

                            if not lines:
                                print(f'{RED} You didn\'t type any code! Make sure to type your code before pressing Enter.{RESET}')
                                continue

                            user_code = '\n'.join(lines)
                            output_buffer = io.StringIO()

                            print('\n| OUTPUT:')
                            try:
                                with contextlib.redirect_stdout(output_buffer):
                                    exec(user_code, {})
                                result = output_buffer.getvalue()
                                if result:
                                    print(result, end='')
                                    print(f'{BLUE}Great job!{RESET}')
                                    print('-----------------------------')
                                else:
                                    print(' (Code ran successfully, but nothing was printed!)')
                            except Exception as e:
                                print(f'{RED} Error in your code: {e}{RESET}')

                            again = input('\n Do you want to try coding another list? (yes/no): ').lower()
                            if again != 'yes':
                                break
                    else:
                        break                                                                                                                                                                                                              
                    con = input(f'{PURPLE}\nDo you wish to continue? yes/no - {RESET}').lower()
                    if con == 'yes':
                        continue
                    else:
                       print(f' \t --- Thankyou for using my menu! cia(see you) next time! --- ')
                       exit()
                       
            elif choice == 8:
                while True:
                    print(f' \t =========== {PINK} FUNCTIONS {RESET} =========== ')
                    print(' \t\t 1 - DEFINITION \n \t\t 2 - EXAMPLES \n \t\t 3 - TRY \n \t\t 4 - BACK TO MAIN MENU')
                    print(' \t ================================== ')
                    pili = int(input(f'{PURPLE}Pick an option: {RESET}'))

                    if pili == 1:
                        print(f'===================================== {PINK} FUNCTION DEFINITION {RESET} ===================================== ')
                        print('• A function is a reusable block of code that runs only when called.')
                        print('• Defined using the def keyword followed by a name, parentheses (), and a colon :')
                        print('• Parameters accept input values when called, and return sends a value back.')
                        print('• Functions help keep your code clean, organized, and free of repetition.')
                        print('=========================================================================================================== ')

                    elif pili == 2:
                        print(f'===================================== {PINK} FUNCTION EXAMPLES {RESET} ===================================== ')
                        print('CODE: \n')
                        print('''def taga_triangle(number):
                        for x in range(number, 0, -1):
                            for y in range(1, x + 1):
                                print(y, end=' ')
                            print()

                    def get_sum(x, y):
                        return x + y

                    def box(size):
                        for x in range(size + 1):
                            for y in range(size + 1):
                                if y == 0 or x == 0 or x == size or y == size:
                                    print('*', end=' ')
                                else:
                                    print(' ', end=' ')
                            print()

                    def my_factorial(number):
                        fact = 1
                        for x in range(number, 0, -1):
                            fact *= x
                        return fact

                    print(my_factorial(4))
                    taga_triangle(3)
                    taga_triangle(5)
                    box(5)
                    print(get_sum(30, 2))
                    print(get_sum(30, 2) * 10)''')

                        print(f'\n{PINK}OUTPUT:{RESET}')

                        def taga_triangle(number):
                            for x in range(number, 0, -1):
                                for y in range(1, x + 1):
                                    print(y, end=' ')
                                print()

                        def get_sum(x, y):
                            return x + y

                        def box(size):
                            for x in range(size + 1):
                                for y in range(size + 1):
                                    if y == 0 or x == 0 or x == size or y == size:
                                        print('*', end=' ')
                                    else:
                                        print(' ', end=' ')
                                print()

                        def my_factorial(number):
                            fact = 1
                            for x in range(number, 0, -1):
                                fact *= x
                            return fact

                        print(my_factorial(4))
                        taga_triangle(3)
                        taga_triangle(5)
                        box(5)
                        print(get_sum(30, 2))
                        print(get_sum(30, 2) * 10)
                        print('=================================================================================================================') 
                    
                    elif pili == 3:
                        while True:
                            print(f'===================================== {PINK} TRY FUNCTION {RESET} ===================================== ')
                            print(' Write and call your own Python function below!')
                            print(' (Indent using spaces, and press Enter on a blank line to run)\n')

                            print(' Here is an example of what you can type:')
                            print('   def greet(name):')
                            print('       print("Hello,", name)')
                            print('   greet("Mimi")')

                            lines = []
                            print('-----------------------------')
                            while True:
                                line = input('| >>> ')
                                if line.strip() == '':
                                    break
                                if line.startswith('>>> '):
                                    line = line[4:]
                                lines.append(line)

                            if not lines:
                                print(f'{RED} You didn\'t type any code! Make sure to type your code before pressing Enter.{RESET}')
                                continue

                            user_code = '\n'.join(lines)
                            output_buffer = io.StringIO()

                            print('\n| OUTPUT:')
                            try:
                                with contextlib.redirect_stdout(output_buffer):
                                    exec(user_code, {})
                                result = output_buffer.getvalue()
                                if result:
                                    print(result, end='')
                                    print(f'{BLUE}Great job!{RESET}')
                                    print('-----------------------------')
                                else:
                                    print(' (Code ran successfully, but nothing was printed!)')
                            except Exception as e:
                                print(f'{RED} Error in your code: {e}{RESET}')

                            again = input('\n Do you want to try coding another function? (yes/no): ').lower()
                            if again != 'yes':
                                break
                    else:
                        break

                    con = input(f'{PURPLE}\nDo you wish to continue? yes/no - {RESET}').lower()
                    if con == 'yes':
                        continue
                    else:
                       print(f' \t --- Thankyou for using my menu! cia(see you) next time! --- ')
                       exit()
            elif choice == 0:
                print(' --- EXIT MENU --- ')
                exit()
            else:
                print(f'\t {RED} ERROR {RESET}')
                exit()
    else:
        print('\t --- Comeback Whenever your ready ^-^ --- ')
        exit()
