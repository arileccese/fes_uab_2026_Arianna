# 📝 Exercicis sobre tuples

print("_______________ex1")
# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.´
tupla = ("Barcelona", "Madrid", "Florencia", "Milán", "Lisboa")
print(tupla[1], tupla[-2])

print("\n_______________ex2")
# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
tupla_num_enteros = (1,2,3,3,5,3)
contador ={}

for i in tupla_num_enteros:
    if i in contador:
        contador[i] +=1
    else:
        contador[i]=1
print(contador)


print("\n_______________ex3")
# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def funcion(numeros: tuple[int, ... ]):
    ordenada = tuple(sorted(numeros))
    print(ordenada)
    return ordenada

funcion((9,8,7,6,5,4,3,2,1))