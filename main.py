import random
word=["a","b","c","d","e","f","g","h","i","j","k","l",'m','n','o','p','q','r','s','t','u','v','w','x','y','z']
try:
    pas=input('how meny chracter: (8-32):')
    pas=int(pas)
    if pas >= 8 and 32>=pas:
        pas=pas-4
        pasw=""
        un=random.randint(2,pas-1)
        e=0
        while not e==pas:
            e=e+1
            if e==1:
                pasw=pasw+word[random.randint(0,25)]
                pasw=pasw.upper()
            elif e==un:
                pasw=pasw+"_"
            else:
                pasw=pasw+word[random.randint(0,25)]
        pasw=pasw+str(random.randint(1000,9999))
        print(pasw)
    else:
        print('error')

except KeyboardInterrupt:
    exit()
except ValueError:
    print("number only")
except:
    print("something is wrong")
