edad=int(input('¿cuantos años tienes?'))
if edad>=18:
    print('¡welcome! al putero.')
else:
    faltan=18 - edad
    print('no menol, tu eres menor de edad. vuelve en ' + str (faltan) + 'años')