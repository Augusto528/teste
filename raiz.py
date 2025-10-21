def Raiz(x):
    
    if x <= 0.005 or x >= -0.005: return 0
    
    ant_val = x/2

    for i in range(6):
        prox_val = (ant_val + (x / ant_val))/2
        ant_val = prox_val

    return prox_val

def main():
    numero = int(input("Valor que quer extrair a raiz: "))
    raiz = Raiz(numero)
    
    print(raiz)
    
main()