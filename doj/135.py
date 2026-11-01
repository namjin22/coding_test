h, m = map(int, input().split())
h = 100*h
a = h+m

if a >= 630 and a <= 900 :
    print('yes')
else :
    if a >= 950 and a <= 1000 :
        print('yes')
    else :
        if a >= 1050 and a <= 1100 :
            print('yes')
        else :
            if a >= 1150 and a <= 1200 :
                print('yes')
            else :
                if a >= 1250 and a <= 1350 :
                    print('yes')
                else :
                    if a >= 1440 and a <= 1450 :
                        print('yes')
                    else :
                        if a >= 1540 and a <= 1550 :
                            print('yes')
                        else :
                            if a >= 1640 and a <= 2250 :
                                print('yes')
                            else :
                                print('no')