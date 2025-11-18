import random

def randomSon(son):
    imkon = 0
    random_son = random.randint(1, 100)
    print(random_son)
    while (imkon <= 5):
        if son == random_son:
            return True
        else:
            if(son > random_son):
                print("Katta son tanladingiz")
                son = int(input("Son tahmin qiling: "))
            else:
                print("Kichik son tanladingiz!")
                son = int(input("Son tahmin qiling: "))
            imkon += 1

    return False