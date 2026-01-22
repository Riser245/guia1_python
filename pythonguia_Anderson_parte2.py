##Ejercicio 3
edad=int(input("Ingresa tu edad:"))
invitacion=(input("tienes invitacion:")).lower()=="si"
vip=(input("Eres vip?")).lower()=="si"

validacion= (edad>=18 and invitacion) or vip

if validacion:
        print("puedes entrar eres mayor de edad y tienes invitacion o eres vip")
else: 
        print("No puedes entrar no tienes invitacion y no eres vip")

##Ejercicio 4
monto=123

billetes_de_10= monto // 10
monedas_de_1= monto % 10

print(f"Estos son los billetes de $10 que te devolvemos son :${billetes_de_10}")
print(f"Estas son las monedas de $1 que te devolvemos son :${monedas_de_1}")


##Ejercicio 5 

numero=int(input("Ingresa un numero:"))

if numero>=10 and numero<=50 and numero!=25:
        print(f"El numero {numero} esta dentro del rango de numeros")
else:
        print(f"El numero {numero} no esta dentro del rango de numeros")



