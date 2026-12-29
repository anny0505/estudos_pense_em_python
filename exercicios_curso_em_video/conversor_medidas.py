distancia = float(input("Informe uma distância em metros: "))

kilometros = distancia/1000
hectometros = distancia/100
decametros = distancia/10
decimetros = distancia*10
centimetros = distancia*100
milimetros = distancia*1000

print(f"{distancia}m equivale a {kilometros}km")
print(f"{distancia}m equivale a {hectometros}hm")
print(f"{distancia}m equivale a {decametros}dam")
print(f"{distancia}m equivale a {decimetros}dm")
print(f"{distancia}m equivale a {centimetros}cm")
print(f"{distancia}m equivale a {milimetros}mm")
