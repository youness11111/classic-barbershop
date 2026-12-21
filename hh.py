A={'a','b','c','d'}
B={'a','e','d','s'}
resultat = set()
for x in A:
    if x in B:
        resultat.add(x)
print(resultat) 