# decides if the individual line is turned on or not
def parser(f, bin, equation):

    # parses the equation into a dictionary
    equation = [i.strip() for i in equation.split("+")]
    parsed = []
    for option in equation:
        # doing this to make the equation easier to compare it to the binary input
        x = {'A': bin['A'], 'B': bin['B'], 'C': bin['C'], 'D': bin['D']}
        option = option + ' '
        i = 0
        while i < len(option):
            if i+1 < len(option) and option[i+1] == "'":
                x[option[i]] = 0
                i += 1
            else:
                x[option[i]] = 1
            i += 1

        del x[' ']
        parsed.append(x)

    # if the binary matches any possible equation combo
    for option in parsed:
        if bin == option:
            return f

    # if that line is not activated, switch it to spaces
    # there's definitely a better way to do this but oh well
    # i used no ai for this
    y = ''
    for i in range(len(f)):
        y = y + ' '
    return y

# builds the whole number
def number(n):

    # convert to binary
    bin = ''
    while n > 0:
        bin = str(n % 2) + bin
        n //= 2

    # add leading zeroes
    while len(bin) < 4:
        bin = '0' + bin

    # convert to dict for easier parsing
    bin = {'A': int(bin[0]), 'B': int(bin[1]), 'C': int(bin[2]), 'D': int(bin[3])}

    # the number thing
    f1 = '   --- '
    f2 = ' |  '
    f3 = '  |'
    f22 = ' |  '
    f33 = '  |'
    f4 = '   --- '
    f5 = ' |  '
    f6 = '  |'
    f55 = ' |  '
    f66 = '  |'
    f7 = '   --- '

    # i made this with kmaps on paper!!!
    f1 = parser(f1, bin, "A'B'C'D' + A'BD + AB'C' + A'C")
    f2 = parser(f2, bin, "A'C'D' + A'BC' + AB'C' + A'BD'")
    f22 = parser(f22, bin, "A'C'D' + A'BC' + AB'C' + A'BD'")
    f3 = parser(f3, bin, "A'B' + A'CD + AB'C' + A'C'D'")
    f33 = parser(f33, bin, "A'B' + A'CD + AB'C' + A'C'D'")
    f4 = parser(f4, bin, "A'BC' + AB'C' + A'B'C + A'CD'")
    f5 = parser(f5, bin, "B'C'D' + A'B'D' + A'CD'")
    f55 = parser(f55, bin, "B'C'D' + A'B'D' + A'CD'")
    f6 = parser(f6, bin, "AB'C' + A'B + A'C' + A'D")
    f66 = parser(f66, bin, "AB'C' + A'B + A'C' + A'D")
    f7 = parser(f7, bin, "B'C'D' + A'BC'D + A'B'C + A'CD'")

    # prints the number
    print('\n', f1,'\n', f2, f3, '\n', f22, f33, '\n', f4, '\n', f5, f6, '\n', f55, f66, '\n', f7, '\n')

# get input
n = int(input('enter number (0-9): '))
if n > 9 or n < 0:
    while n > 9 or n < 0:
        n = int(input('try again: '))

number(n)
