from sum import qoshuv
from minus import ayiruv
from kopaytiruv import multiply
from boluv import divide
from tahmin import randomSon
# qoshuv(5, 6)
# ayiruv(10, 5)
# multiply(3, 3)
# divide(625, 25)

while True:
    son = int(input("Son tahmin qiling: "))
    natija = randomSon(son)
    if natija == True:
        print("To'g'ri topdingiz")
        break
    else:
        print("Topa olmadingiz!")
        break

