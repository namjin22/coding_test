A = input()
B = input()
if A == 'S' and B == 'R':
    print("S")
else:
    if A == 'R' and B == 'P':
        print("S")
    else:
        if A == 'P' and B == 'S':
            print("S")
        else:
            if A == 'K':
                print("S")

if B == 'S' and A == 'R':
    print("M")
else:
    if B == 'R' and A == 'P':
        print("M")
    else:
        if B == 'P' and A == 'S':
            print("M")
        else:
            if B == 'K':
                print("M")