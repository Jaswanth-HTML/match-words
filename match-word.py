def match_word(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)
    
    print(f"List of words with first and last character same\n{lst}")
    return ctr

LiSt = []

while True:
    x = input("Enter a word(enter 'done' to finish):- ").lower()
    LiSt.append(x)
    if x == "done":
        count = match_word(LiSt)
        print(f"Number of words having first and last character same:- {count}")
        break