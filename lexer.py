#CS3500 HW1
#Josh Chamberlain
#2/24/2026 10:46PM


#might be unnecessary in python but would take too long to remove and update file so it's staying
def breakDown(string):
    chars = []
    for char in string:
        chars.append(char)
    return chars
        

def intCheck(chars):
    items = breakDown(chars)
    first = items.pop(0)
    if (first == '+' or first == '-' or first.isdigit()):
        for item in items:
            if item.isdigit():
                continue
            else:
                return False
    else: 
        return False
    return True

def decCheck(chars):
    numCount = 0
    decCount = 0
    items = breakDown(chars)
    first = items.pop(0)
    if (first == '+' or first == '-' or first.isdigit()):
        if first.isdigit():
            numCount = 1
        for char in items:
            if char.isdigit():
                numCount+= 1
                continue
            elif char == '.' and numCount > 0:
                decCount+=1
                numCount = 0
                continue
            else:
                return False
        if numCount > 0 and decCount == 1:
            return True
        else:
            return False
    else: 
        return False
            

def sciCheck(chars):
    E_index = chars.find('E')
    if E_index < 3:
        return False
    
    start = chars[:E_index]
    end = chars[E_index+1:]
    if decCheck(start) and intCheck(end):
        return True
    
    return False

def hexCheck(chars):
    hexList = ['0','1','2','3','4','5','6','7','8','9','A','B','C','D','E','F']

    for i in range(len(chars)-1):
        if chars[i] in hexList:
            continue
        else:
            return False
    
    if chars[-1] == 'H':
        return True

def charCheck(chars):
    hexList = ['0','1','2','3','4','5','6','7','8','9','A','B','C','D','E','F']

    if len(chars) != 3:
        return False
    
    if chars[0] in hexList and chars[1] in hexList and chars[2] == 'X':
        return True
    else:
        return False

def keyCheck(word):
    keyWords = ['FUNCTION', 'IF', 'ELSE', 'WHILE', 'END', 'WRITE']

    if word in keyWords:
        return True
    else:
        return False

def strCheck(sentence):
    chars = breakDown(sentence)

    if (len(chars) <3):
        return False
    
    first = chars.pop(0)
    last = chars.pop(-1)

    if (first == '"' and last == '"'):
        for char in chars:
            if (char == '"' or char == ' '):
                return False
        return True
    else:
        return False

def airCheck(des): #This one hurt I just couldnt think of a better way so here you go
    type_des_chars = ['A', 'G', 'J', 'D', 'F', 'L']
    man_des_chars = ['A', 'K', 'M', 'N', 'Y']

    if len(des) == 3:
        if des[0] in type_des_chars and des[1].isdigit() and des[2] in man_des_chars:
            return True
        else:
            return False
    elif len(des) == 4:
        if des[0] in type_des_chars and des[1].isdigit() and des[2].isdigit() and des[3] in man_des_chars:
            return True
        elif des[0] in type_des_chars and des[1].isdigit() and des[2] in man_des_chars and des[3].isdigit():
            return True
        else:
            return False
    elif len(des) == 5:
        if des[0] in type_des_chars and des[1].isdigit() and des[2] in man_des_chars and des[3] == '-' and des[4] in type_des_chars:
            return True
        elif des[0] in type_des_chars and des[1].isdigit() and des[2].isdigit() and des[3] in man_des_chars and des[4].isdigit():
            return True
        elif des[0] in type_des_chars and des[1].isdigit() and des[2] in man_des_chars and des[3].isdigit() and des[4].isdigit():
            return True
        else: 
            return False
    elif len(des) == 6:
        if des[0] in type_des_chars and des[1].isdigit() and des[2].isdigit() and des[3] in man_des_chars and des[4] == '-' and des[5] in type_des_chars:
            return True
        elif des[0] in type_des_chars and des[1].isdigit() and des[2].isdigit() and des[3] in man_des_chars and des[4].isdigit() and des[5].isdigit():
            return True
        elif des[0] in type_des_chars and des[1].isdigit() and des[2] in man_des_chars and des[3].isdigit() and des[4] == '-' and des[5] in type_des_chars:
            return True
        else:
            return False
    elif len(des) == 7:
        if des[0] in type_des_chars and des[1].isdigit() and des[2].isdigit() and des[3] in man_des_chars and des[4].isdigit() and des[5] == '-' and des[6] in type_des_chars:
            return True
        else:
            return False
    elif len(des) == 8:
        if des[0] in type_des_chars and des[1].isdigit() and des[2].isdigit() and des[3] in man_des_chars and des[4].isdigit() and des[5].isdigit() and des[6] == '-' and des[7] in type_des_chars:
            return True
        else:
            return False
    else:
        return False

def idCheck(chars):
    if chars[0].isalpha():
        for char in chars:
            if (char.isalpha() or char.isdigit() or char == '_'):
                continue
            else: 
                return False
        return True
    return False

def phoneCheck(sequence):
    if len(sequence) == 12:
        if sequence[0].isdigit() and sequence[1].isdigit() and sequence[2].isdigit() and sequence[3] == '.' and sequence[4].isdigit() and sequence[5].isdigit() and sequence[6].isdigit() and sequence[7] == '.' and sequence[8].isdigit() and sequence[9].isdigit() and sequence[10].isdigit() and sequence[11].isdigit(): 
            return True
        elif sequence[0].isdigit() and sequence[1].isdigit() and sequence[2].isdigit() and sequence[3] == '-' and sequence[4].isdigit() and sequence[5].isdigit() and sequence[6].isdigit() and sequence[7] == '-' and sequence[8].isdigit() and sequence[9].isdigit() and sequence[10].isdigit() and sequence[11].isdigit(): 
            return True
        else:
            return False
    elif len(sequence) == 13:
        if  sequence[0] == '(' and sequence[1].isdigit() and sequence[2].isdigit() and sequence[3].isdigit() and sequence[4] == ')' and sequence[5].isdigit() and sequence[6].isdigit() and sequence[7].isdigit() and sequence[8] == '-' and sequence[9].isdigit() and sequence[10].isdigit() and sequence[11].isdigit() and sequence[12].isdigit(): 
            return True
        else:
            return False
    else:
        return False

if __name__ == "__main__":
    num = int(input())
    vals = []

    for i in range(num):
        temp = input()
        vals.append(temp)

    print(num)

    for i in range(num):
        if intCheck(vals[i]):
            print(f'{i+1}: Integer')
        elif decCheck(vals[i]):
            print(f'{i+1}: Decimal')
        elif sciCheck(vals[i]):
            print(f'{i+1}: Scientific')
        elif hexCheck(vals[i]):
            print(f'{i+1}: Hexadecimal')
        elif charCheck(vals[i]):
            print(f'{i+1}: Character')
        elif keyCheck(vals[i]):
            print(f'{i+1}: Keyword')
        elif strCheck(vals[i]):
            print(f'{i+1}: String')
        elif airCheck(vals[i]):
            print(f'{i+1}: Aircraft')
        elif idCheck(vals[i]):
            print(f'{i+1}: Identifier')
        elif phoneCheck(vals[i]):
            print(f'{i+1}: Phone')
        else:
            print(f'{i+1}: INVALID!')