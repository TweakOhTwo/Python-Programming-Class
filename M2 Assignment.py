# Written by: Mike Phillips
# M2 Assignment: Variables, Data Types & Expressions

# Instantiate variables
num1 = 10
num2 = 5
num3 = 7
num4 = 50
manipString = "I enjoy mangos"


def main():
    
    math_problems()
    manipulate_string()
    boolean_test()
    

# Mathmatical operations requirement
def math_problems():
    print("\n--Math segment--")

    mathText = "Answer for (7 * 10) / 5 equals"
    result = (num3 * num1) / num2
    print(mathText, result)

    mathText = "Answer for 50 - (5 * 7) + 10 equals"
    result = num4 - (num2 * num3) + num1
    print(mathText, result)


# String manipulation requirement
def manipulate_string():
    print("\n--String segment--")
    print("The initial string is:", manipString)

    # Concantenation, slicing, and formatting put together
    stringText = "The words '{}' and '{}' and '{}' put together is " \
                    + manipString 
    print(stringText.format(manipString[:1], 
                            manipString[2:7], 
                            manipString[8:]))


# Boolean expression requirement
def boolean_test():
    print("\n--Boolean segment--")

    # True output
    outputBool = (num2 * num3) is (num3 * num2)
    outputString = "It is {} that (5 * 7) is equal to (7 * 5)"
    print(outputString.format(outputBool))

    # False output
    outputBool = (num1 - num3) is (num3 - num1)
    outputString = "it is {} that (5 - 7) is equal to (7 - 5)"
    print(outputString.format(outputBool))

# Execute program
main()