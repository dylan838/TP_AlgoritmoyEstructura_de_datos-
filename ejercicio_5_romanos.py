#eje 5:
#Desarrollar una función que permita convertir un número romano en un número decimal.
def valor(c):
    if c == 'I': return 1
    if c == 'V': return 5
    if c == 'X': return 10
    if c == 'L': return 50
    if c == 'C': return 100     
    if c == 'D': return 500
    if c == 'M': return 1000


def romano_a_decimal(romano):
    if len(romano) == 1:
        return valor(romano[0])
        
    if valor(romano[0]) < valor(romano[1]):
        return valor(romano[1]) - valor(romano[0]) + romano_a_decimal(romano[2:])
    else:
        return valor(romano[0]) + romano_a_decimal(romano[1:])
    

print(romano_a_decimal("V")) 
print (romano_a_decimal ("M"))
print (romano_a_decimal("L"))
print (romano_a_decimal("V"))
print (romano_a_decimal("X"))
