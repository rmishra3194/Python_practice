fin = open('words.txt')
line = fin.readline()


'''for line in fin:
    word = line.strip()
    print(word)'''

'''for line in fin:
    word = line.strip()
    if len(word) > 20:
        print(word)'''

for line in fin:
    letter = "e"
    word = line.strip()
    if letter not in word == True:
        print(word)

'''def has_no_e(text):
    letter = "e"
    for line in fin:
    word = line.strip()
    if letter not in word == True:
        print(word)'''

def has_no_e(word):
    if "e" not in word:
        return True
    else:
        return False

print(has_no_e('appl'))

fin = open('words.txt')
line = fin.readline()

def has_no_e(fin):
    no_e = 0
    total = 0
    for line in fin:
        word = line.strip()
        if word:
            total += 1
            if "e" not in word:
                print(word)
                no_e += 1
    perc_e = (no_e / total * 100)
    return no_e, perc_e
    

print(has_no_e(fin))

