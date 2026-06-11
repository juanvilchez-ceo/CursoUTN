"""
simplesstr_color = 'Red'
num_of_cards = 56
pi_number = 13.1416
buy_list = ['Bread', 'Rise', 'Oil']


str_red, str_blue = 'Red', 'Blue'
cards, half_cards = 56, 28
pi_number, g_force = [3.1415, 9.8]
ltr1, ltr2, ltr3 = 'Red'
ValoresA, ValoresB='A',0

print(simplesstr_color)
print (pi_number)
print (g_force)
print(ltr2)
print(buy_list[0])
print(ValoresB)

Color="Rojo"
print (Color)
Color=1
print (Color)
"""

""" es para hacer comentarios
num1=input("Ingrese valor a")
num1=int(num1)
num2=int(input("ingrese valor b:"))
print (num1+num2)
print (Color)
"""
""" condicion simple
sueldo=int(input("Ingrese cual es su sueldo: "))
if sueldo>3000:
    print("debe pagar impuestos")
    print("muy caros")

sueldo=int(input("Ingrese cual es su sueldo: "))
if sueldo>3000:
    if sueldo<5000:
        print("paga poco impuestos")
    else:
        print("paga mucho impuestos")
else:
    print("no paga impuestos")

num1=input("Ingrese valor a")
num1=int(num1)
num2=int(input("ingrese valor b:"))

if num1>num2:
    print("el mayor es")
    print(num1)
else:
    if num1<num2:
        print("el mayor es")
        print(num2)
    else:
        print("los numeros son iguales")
"""

"""
x=1
while x<=100:
    print(x)
    x=x+1
"""
""""
dia=str(input("ingrese dia de semana"))
match dia:
    case "lunes":
        print("inicio de semana")
    case "viernes":
        print("tu cuerpo lo sabe")
    case _:
        print("dia no válido")
"""
"""
puntaje=85
match puntaje:
    case 100:
        print("exelente")
    case 90 | 80 | 70: #multiple valores
        print("buen trabajo")
    case _ if puntaje<60:
        print("reprobado")
    case _:
        print("puntaje no destacado")
"""
"""
cantidad=0
x=1
n=int(input("ingrese valor "))
while x<=n:
    largo=float(input("ingrese medida de la pieza"))
    if largo>=1.2 and largo<=1.3:
        cantidad=cantidad+1
    x=x+1
print("la cantidad de piezas es")
print(cantidad)
"""
"""
print("con while")
x=0
while x<11:
    print(x)
    x=x+1
print("con for")

x=5
for x in range(11): #por defecto incrementa de a uno y empieza con 0
    print(x)

print("con for desde 5 pero con variable")
x=5
for x in range(x,11): #por defecto incrementa de a uno y empieza con 0
    print(x)

print("con for desde 5")

for x in range(5,11):
    print(x)

print("con for decremento")
for x in range(9,0,-1):
    print(x)    

print("con salto de a dos")
for x in range(1,11,2):
    print(x)
"""
"""
#funciones
def sumar2():
    num1=int(input("ingrese el numero 1"))
    num2=int(input("ingrese el numero 2"))
    suma=num1+num2
    print("la suma es: ", suma)
    Resp()

def Resp():
    print("fin")

sumar2()
"""
"""
def mostrar_mensaje(mensaje):
    #print("*************************************************")
    print(mensaje)
    #print("*************************************************")
    
def sumar(valor1: int,valor2: int):
    
    if valor1 == valor2:
        return "whatt?"
    else:
        return valor1+valor2
        
    #print("la suma es: ", suma)
    #mostrar_mensaje("La suma de los dos valores es: " + str(suma))

mostrar_mensaje("El programa calcula la suma de dos valores ingresados por teclado.")
v1=int(input("Ingrese el primer valor:"))
v2=int(input("Ingrese el segundo valor:"))
mostrar_mensaje("La suma de los dos valores es: " + str(sumar(v1,v2)))
mostrar_mensaje("Gracias por utilizar este programa")
"""
"""
#excepciones
while True:
    try:
        v1=int(input("Ingrese el primer valor:"))
        v2=int(input("Ingrese el segundo valor:"))
        divid=v1/v2
        print ("la div es", divid)
   # except ValueError:
   #     print("valor no numerico")
   # except ZeroDivisionError:
   #     print("error div por cero")
   #esto es para la clase que viene que es mostrar el error que saltó en phyton
   # except Exception as e:
   #     print(f"Detalle: {e}")

    except Exception as e: 
        print(f"Problema con la operación")
        print(f"Tipo de error: {type(e).__name__}") 
        print(f"Mensaje del error: {e}")

   # except:
   #     print("otro error")
    resp=input("sigue operando? [s/n]")
    if resp=="n":
        break #corta el sistema
"""

#LISTAS

"""
lista=[10,7,3,7,2]
suma=0
x=0
while x<len(lista):
    suma=suma+lista[x]
    x=x+1
print("Los elementos de la lista son")
print(lista)
print("La suma de todos sus elementos es")
print(suma)

lista=[10, 20, 30]
print(len(lista)) # imprime un 3
lista.append(100)
print(len(lista)) # imprime un 4
print(lista[0]) # imprime un 10
print(lista[3]) # imprime un 100

#definimos una lista vacia
lista=[]
#disponemos un ciclo de 5 vueltas
for x in range(5):
    valor=int(input("Ingrese un valor entero:"))
    lista.append(valor)
#imprimimos la lista
print(lista)
#---------
lista=[]
valor=int(input("Ingresar valor (0 para finalizar):"))
while valor!=0:
 lista.append(valor)
 valor=int(input("Ingresar valor (0 para finalizar):"))
print("Tamano de la lista:")
print(len(lista))
print(lista)
#--------------
lista=[]
for x in range(5):
 valor=int(input("Ingrese valor:"))
 lista.append(valor)
mayor=lista[0]
for x in range(1,len(lista)):
 if lista[x]>mayor:
    mayor=lista[x]
print("Lista completa")
print(lista)
print("Mayor de la lista")
print(mayor)

#listas paralelas 
nombres=[]
edades=[]
for x in range(5):
    nom=input("Ingrese el nombre de la persona:")
    nombres.append(nom)
    ed=int(input("Ingrese la edad de dicha persona:"))
    edades.append(ed)
print("Nombre de las personas mayores de edad:")
for x in range(5):
    if edades[x]>=18:
        print(nombres[x])

#ordenar
sueldos=[]
for x in range(5):
 valor=int(input("Ingrese sueldo:"))
 sueldos.append(valor)
print("Lista sin ordenar")
print(sueldos)
for x in range(4):
 if sueldos[x]>sueldos[x+1]:
  aux=sueldos[x]
  sueldos[x]=sueldos[x+1]
  sueldos[x+1]=aux
print("Lista con el último elemento ordenado")
print(sueldos)

#componentes tipo lista
lista=[[1,2,3], [4,5,6], [7,8,9], [10,11,12]]
# imprimimos la lista completa
print(lista)
print("---------")
# imprimimos la primer componente
print(lista[0])
print("---------")
# imprimimos la primer componente de la lista contenida
# en la primer componente de la lista principal
print(lista[0][0])
print("---------")
# imprimimos con un for la lista contenida en la primer componente
for x in range(len(lista[0])):
 print(lista[0][x])
print("---------")
# imprimimos cada elemento entero de cada lista contenida en la lista
for k in range(len(lista)):
    for x in range(len(lista[k])):
        print(lista[k][x])

#problema 2
lista=[[1,1,1,1,1], [2,2,2,2,2]]
suma1=lista[0][0]+lista[0][1]+lista[0][2]+lista[0][3]+lista[0][4]
print(suma1)
suma2=lista[1][0]+lista[1][1]+lista[1][2]+lista[1][3]+lista[1][4]
print(suma2)
print("----------")
suma1=0
for x in range(len(lista[0])):
    suma1=suma1+lista[0][x]
suma2=0
for x in range(len(lista[1])):
    suma2=suma2+lista[1][x]
print(suma1)
print(suma2)
print("----------")
for k in range(len(lista)):
 suma=0
 for x in range(len(lista[k])):
    suma=suma+lista[k][x]
 print(suma)

#eliminar en listas
lista=[1,2,3,4,5]
lista.pop(-1)
print(lista)

lista=[1,2,3,4,5]
for x in range(3):
 lista.pop(0)
 print(lista)
#existen los indices negativos
 lista=[1,2,3,4,5]
lista.pop(-1)
print(lista)
#otra forma
lista=[1,2,3,4,5]
del(lista[-1])
print(lista)

del(lista)
print(lista)

#tuplas y diccionarios
tupla=(1, 2, 3)
fecha=(25, "Diciembre", 2016)
punto=(10, 2)
persona=("Rodriguez", "Pablo", 43)
print(tupla)
print(fecha)
print(punto)
print(persona)

print(punto[0]) # primer elemento de la tupla
print(punto[1]) # segundo elemento de la tupla
punto[0]=70 # esto no se puede hacer xq no se puede modificar tuplas

def cargar_fecha():
    dd=int(input("Ingrese numero de dia:"))
    mm=int(input("Ingrese numero de mes:"))
    aa=int(input("Ingrese numero de año:"))
    return (dd,mm,aa)

def imprimir_fecha(fecha):
    print(fecha[0],fecha[1],fecha[2],sep="/")
# bloque principal
fecha=cargar_fecha()
imprimir_fecha(fecha)

empleado=["juan", 53, (25, 11, 1999)]
print(empleado)
empleado.append((1, 1, 2016))
print(empleado)

#se define una tupla y auque no permite modificar sus datos si se puede modificar 
# los datos de una lista dentro de una tupla pero sin modificar la estructura
alumno=("pedro",[7, 9])
print(alumno)
#ATENCION AQUI QUE SI PUEDO MODIFICAR LOS ELEMENTOS DE UNA LISTA DENTRO DE UNA TUPLA
alumno[1].append(10)
print(alumno)

#"otra forma de recorrer la lista"
lista=[3, 3, 50, 7, 9]
for mivalor in lista:
    print(mivalor)
"equivalente a"
print("------------")
lista=[3, 3, 50, 7, 9]
for x in range(len(lista)):
    print(lista[x])

#problema 1
def cargar():
    lista=[]
    for x in range(5):
        num=int(input("Ingrese un valor:"))
        lista.append(num)
    return lista

def imprimir(lista):
    print("Lista completa")
    for elemento in lista:
        print(elemento)

def mayor(lista):
    may=lista[0]
    for elemento in lista:
        if elemento>may:
            may=elemento
    print("El elemento mayor de la lista es",may) 

def sumar_elementos(lista):
    suma=0
    for elemento in lista:
        suma=suma+elemento
    print("La suma de todos sus elementos es",suma)
# bloque principal
lista=cargar()
imprimir(lista)
mayor(lista)
sumar_elementos(lista)

#diccionarios
productos={"manzanas":39, "peras":32, "lechuga":17}
print(productos)

def imprimir(paises):
    for clave in paises:
        print(clave, paises[clave])
# bloque principal
paises={"argentina":40000000, "españa":46000000, "argentina":190000000, "uruguay":3400000}
imprimir(paises)

#problema 2
def cargar():
    productos={}
    for x in range(5):
        nombre=input("Ingrese el nombre del producto:")
        precio=int(input("Ingrese el precio:"))
        productos[nombre]=precio
    return productos

def imprimir(productos):
    print("Listado de todos los articulos")
    for nombre in productos:
        print(nombre, productos[nombre])

def imprimir_mayor100(productos):
    print("Listado de articulos con precios mayores a 100")
    for nombre in productos:
        if productos[nombre]>100:
            print(nombre)

# bloque principal
productos=cargar()
imprimir(productos)
imprimir_mayor100(productos)

#problema 3
def cargar():
    diccionario={}
    continua="s"
    while continua=="s":
        caste=input("Ingrese palabra en castellano:")
        ing=input("Ingrese palabra en ingles:")
        diccionario[ing]=caste
        continua=input("Quiere cargar otra palabra:[s/n]")
    return diccionario

def imprimir(diccionario):
    print("Listado completo del diccionario")
    for ingles in diccionario:
        print(ingles,diccionario[ingles])

def consulta_palabra(diccionario):
    pal=input("Ingrese la palabra en ingles a consultar:")
    if pal in diccionario:
        print("En castellano significa:",diccionario[pal])
# bloque principal
diccionario=cargar()
imprimir(diccionario)
consulta_palabra(diccionario)

#diccionario con listas
def cargar():
    productos={}
    continua="s"
    while continua=="s":
        codigo=int(input("Ingrese el codigo del producto:"))
        descripcion=input("Ingrese la descripcion:")
        precio=float(input("Ingrese el precio:"))
        stock=int(input("Ingrese el stock actual:"))
        productos[codigo]=(descripcion,precio,stock)
        continua=input("Desea cargar otro producto[s/n]?")
    return productos

def imprimir(productos):
    print("Listado completo de productos:")
    for codigo in productos:
        print(codigo,productos[codigo][0],productos[codigo][1],productos[codigo][2])

def consulta(productos):
    codigo=int(input("Ingrese el codigo de articulo a consultar:"))
    if codigo in productos:
        print(productos[codigo][0],productos[codigo][1],productos[codigo][2])

def listado_stock_cero(productos):
    print("Listado de articulos con stock en cero:")
    for codigo in productos:
        if productos[codigo][2]==0:
            print(codigo,productos[codigo][0],productos[codigo][1],productos[codigo][2])
# bloque principal
productos=cargar()
imprimir(productos)
consulta(productos)
listado_stock_cero(productos)

#problema 2 vemos que en un diccionario cargamos una lista que contiene una tupla
#es el mejor ejemplo para ver como anidamos tipos de datos
def cargar():
    agenda={}
    continua1="s"
    while continua1=="s":
        fecha=input("ingrese la fecha con formato dd/mm/aa:")
        continua2="s"
        lista=[]
        while continua2=="s":
            hora=input("Ingrese la hora de la actividad con formato hh:mm ")
            actividad=input("Ingrese la descripcon de la actividad:")
            lista.append((hora,actividad))
            continua2=input("Ingresa otra actividad para la misma fecha[s/n]:")
        agenda[fecha]=lista
        continua1=input("Ingresa otra fecha[s/n]:")
    return agenda

def imprimir(ag):
    print("Listado completa de la agenda")
    for fecha in ag:
        print("Para la fecha:",fecha)
        for hora,actividad in ag[fecha]:
            print(hora,actividad)

def consulta_fecha(agenda):
    fecha=input("Ingrese la fecha que desea consultar:")
    if fecha in agenda:
        for hora,actividad in agenda[fecha]:
            print(hora,actividad)
    else:
        print("No hay actividades agendadas para dicha fecha")

# bloque principal
agenda=cargar()
imprimir(agenda)
consulta_fecha(agenda)

#indices negativos
lista1=[0,1,2,3,4,5,6]
print(lista1[-1]) # 6
print(lista1[-2]) # 5
print(lista1[-2:]) # 5
print(lista1[:-2]) # el valor de la derecha es el quiebre
#problema 1
def capicua(cadena):
    indice=-1
    iguales=0
    for x in range(0,len(cadena)//2):
        if cadena[x]==cadena[indice]:
            iguales=iguales+1
        indice=indice-1
    print(cadena)
    if iguales==(len(cadena)//2):
        print("Es capicua")
    else:
        print("No es capicua")

# bloque principal
capicua("neuquen")
capicua("casa")

#Variables enteras, flotantes y cadenas de caracteres
print("Datos de la primer persona")
nombre1=input("Ingrese nombre:")
edad1=int(input("Ingrese la edad:"))
altura1=float(input("Ingrese la altura Ej 1.75:"))
print("Datos de la segunda persona")
nombre2=input("Ingrese nombre:")
edad2=int(input("Ingrese la edad:"))
altura2=float(input("Ingrese la altura Ej 1.75:"))
print("La persona mas alta es:")
if altura1>altura2:
    print(nombre1)
else:
    print(nombre2)

#---
nombre='juan'
print(nombre[0]) #se imprime una j
if nombre[0]=="j": #verificamos si el primer caracter del string es una j
    print(nombre)
    print("comienza con la letra j")
print(nombre[0])
print(len(nombre))
print(nombre+'h')

nombre1="mAriA"
print(nombre1)
nombre2=nombre1.upper()
print(nombre2)
nombre3=nombre1.lower()
print(nombre3)
nombre4=nombre1.capitalize()
print(nombre4)
#--------------------------------------------------------
#archivos de texto
#crear y escribir
archi1=open("datos.txt","w")#por defecto la ruta del proyecto
archi1.write("Primer lín.\n") 
archi1.write("Segunda lín.\n")
archi1.write("Tercer lín.\n")
archi1.close()
#leer
archi1=open("datos.txt","r")
contenido=archi1.read()
print(contenido)
archi1.close()

print('----------')

archi1=open("datos.txt","r")
linea=archi1.readline()
while linea!='':
    print(linea, end='')#el end='' evita doble salto de linea xq ya tiene cargado un salto \n
    linea=archi1.readline()
archi1.close()

print('----------')

archi1=open("datos.txt","r")
linea=archi1.readline()
linea=archi1.readline()
print(linea, end='')
archi1.close()

print('----------')

archi1=open("datos.txt","r")
i=0
for linea in archi1:
    print(linea, end='')
    print(i)
    i=i+1
archi1.close()

print('agrego linea',i+1)
archi1=open("datos.txt","a") # la diferencia del r+ con a es 
#que r+ puede pisar alguna posicion y a solo agrega al último

archi1.write("nueva línea nro" + str(i+1) + ".\n")
archi1.close()
print('----------')
archi1=open("datos.txt","r")
contenido=archi1.read()
print(contenido)
archi1.close()

#borro el archivo
#Para eliminar un archivo en Python, importar el módulo os y usa la función os.remove() 
# pasándole la ruta o el nombre del archivo
archivo = "datos.txt"
import os
if os.path.exists(archivo):
    os.remove(archivo)
    print("El archivo ha sido eliminado.")
else:
    print("El archivo no existe.")
#----------------------------------------------------------
#CLASE 13
#f-strings
valor1=int(input("Ingrese primer valor:"))
valor2=int(input("Ingrese segundo valor:"))
suma=valor1+valor2
print(f"La suma de {valor1} y {valor2} es {suma}")

lista=[2000, 500, 17000, 24, 7]
for elemento in lista:
    print(f"{elemento:10}")#:10 ESPACIO PARA 10 CACTERES (PARECIDO A UNA SANGRIA)
print("----------")
print(f"{sum(lista):10}")
print("----------------------")

lista=[30.195, 400.2, 20.5555, 18.34, 67.0]
for elemento in lista:
 print(f"{elemento:10.2f}")#2f LIMITA A DOS DECIMALES Y REDONDEA
print("----------------------")

valor1=10
print(f"{{valor1}} tiene el valor {valor1}")
print("----------------------")

valor1=1000
valor2=340
suma=valor1+valor2
cadena=f"""#tengo que comenta xq me da error en los comentarios
#{valor1:5}
#{valor2:5}
#-----
#{suma:5}
"""
print(cadena)

print("Segunda forma es "+str(valor1)+" y "+str(valor2)+" es "+str(suma))
print("Tercer forma es {} y {} es {}".format(valor1, valor2, suma))

#----------------------------------
#bibliotecas estandar
import random
dado1=random.randint(1,6)
dado2=random.randint(1,6)
print("Primer dado:",dado1)
print("Segundo dado:",dado2)
suma=dado1+dado2
if suma==7:
 print("Gano")
else:
 print("Perdio")
#-----------------------------------

import random
def cargar():
 lista=[]
 for x in range(10):
    lista.append(random.randint(0,1000))
 return lista
def imprimir(lista):
    print(lista)
def mezclar(lista):
    random.shuffle(lista)

# bloque principal
#aqui podemos ver las librerias https://docs.python.org/3/library/
lista=cargar()
print("Lista generada aleatoriamente")
imprimir(lista)
mezclar(lista)
print("La misma lista luego de mezclar")
imprimir(lista)
#------------------------------------------------
#importo la clase factorial de match
from math import factorial
valor=int(input("Ingrese un valor:"))
resu=factorial(valor)
print("El factorial de",valor,"es",resu)

#------------------------------------------------
#manejo de fechas
#1. Importar módulos
from datetime import datetime, date, time, timedelta
import time as time_module
import calendar
#2. Creación de Objetos de Fecha y Hora
# Fecha actual
fecha_actual = date.today()
print("Fecha actual:", fecha_actual)
# DateTime actual
ahora = datetime.now()
print("Fecha y hora actual:", ahora)
# Crear fecha específica
fecha_especifica = date(2024, 1, 15)
print("Fecha específica:", fecha_especifica)
# Crear datetime específico
dt_especifico = datetime(2024, 1, 15, 14, 30, 45)
print("DateTime específico:", dt_especifico)
print("--------------------------------")

hoy = datetime.now()
print("Año:", hoy.year)
print("Mes:", hoy.month)
print("Día:", hoy.day)
print("Hora:", hoy.hour)
print("Minuto:", hoy.minute)
print("Segundo:", hoy.second)
print("Microsegundo:", hoy.microsecond)
print("Día de la semana:", hoy.weekday()) # 0=Lunes, 6=Domingo
print("Día del año:", hoy.timetuple().tm_yday)

print("--------------------------------")


# Calculadora de edad
def calcular_edad(fecha_nacimiento):
 hoy = date.today()
 edad = hoy.year - fecha_nacimiento.year
 if (hoy.month, hoy.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
    edad -= 1
 return edad
# Uso
nacimiento = date(1990, 5, 15)
print("Edad:", calcular_edad(nacimiento))
# Días hasta cumpleaños
def dias_hasta_cumple(fecha_nacimiento):
 hoy = date.today()
 proximo_cumple = date(hoy.year, fecha_nacimiento.month,
fecha_nacimiento.day)

 if proximo_cumple < hoy:
   proximo_cumple = date(hoy.year + 1, fecha_nacimiento.month,
fecha_nacimiento.day)

 return (proximo_cumple - hoy).days
print("Días hasta próximo cumpleaños:", dias_hasta_cumple(nacimiento))
# Validación de fecha
def es_fecha_valida(anio, mes, dia):
    try:
        date(anio, mes, dia)
        return True
    except ValueError:
        return False
print("¿31 de febrero es válido?", es_fecha_valida(2024, 2, 31))

print("--------------------------------")

hoy = datetime.now()
formatos = {
 "%Y": "Año con 4 dígitos",
 "%y": "Año con 2 dígitos",
 "%m": "Mes (01-12)",
 "%d": "Día (01-31)",
 "%H": "Hora (00-23)",
 "%I": "Hora (01-12)",
 "%M": "Minuto (00-59)",
 "%S": "Segundo (00-59)",
 "%f": "Microsegundos",
 "%A": "Nombre día completo",
 "%a": "Nombre día abreviado",
 "%B": "Nombre mes completo",
 "%b": "Nombre mes abreviado",
 "%p": "AM/PM",
 "%Z": "Zona horaria",
 "%z": "UTC offset"
}
for formato, descripcion in formatos.items():
 print(f"{formato}: {hoy.strftime(formato)} - {descripcion}")

print("--------------------------------")
 #operaciones
hoy = datetime.now()
# Sumar días
futuro = hoy + timedelta(days=7)
print("En 7 días:", futuro)
# Restar horas
pasado = hoy - timedelta(hours=24)
print("Hace 24 horas:", pasado)
# Combinar operaciones
complejo = hoy + timedelta(days=2, hours=3, minutes=30)
print("En 2 días, 3 horas y 30 minutos:", complejo)
# Diferencia entre fechas
diferencia = futuro - pasado
print("Diferencia:", diferencia)
print("Días de diferencia:", diferencia.days)
print("Segundos de diferencia:", diferencia.total_seconds())
diferencia =  pasado-futuro
print("Diferencia:", diferencia)


#-----------------------------------
#CLASE 14
#POO

#estos ejemplos serian una programacion estructurada
import operacioneslista
lista=operacioneslista.cargar()
operacioneslista.imprimir_mayor(lista)
operacioneslista.imprimir_suma(lista)

from mayormenor import mayor#solo me iporta la funcion mayor
valor1=int(input("Ingrese primer valor:"))
valor2=int(input("Ingrese segundo valor:"))
print("El mayor de los dos valores es",mayor(valor1,valor2)) 


class Persona:
    def inicializar(self,nom):
        self.nombre=nom
    def imprimir(self):
        print("Nombre",self.nombre)

# bloque principal
persona1=Persona()
persona1.inicializar("Pedro")
persona1.imprimir()
persona2=Persona()
persona2.inicializar("Carla")
persona2.imprimir()

class Alumno:
    def inicializar(self,nombre,nota):
        self.nombre=nombre
        self.nota=nota
    def imprimir(self):
        print("Nombre:",self.nombre)
        print("Nota:",self.nota)
    def mostrar_estado(self):
        if self.nota>=4:
           print("Regular")
        else:
            print("Libre")
# bloque principal
alumno1=Alumno()
alumno1.inicializar("diego",2)
alumno1.imprimir()
alumno1.mostrar_estado()
alumno2=Alumno()
alumno2.inicializar("ana",10)
alumno2.imprimir()
alumno2.mostrar_estado()

#usando metodo __init__

class Empleado:
    def __init__(self):
        self.nombre=input("Ingrese el nombre del empleado:")
        self.sueldo=float(input("Ingrese el sueldo:"))
    def imprimir(self):
        print("Nombre:",self.nombre)
        print("Sueldo:",self.sueldo)
    def paga_impuestos(self):
        if self.sueldo>3000:
            print("Debe pagar impuestos")
        else:
            print("No paga impuestos")

 # bloque principal
empleado1=Empleado()
empleado1.imprimir()
empleado1.paga_impuestos()

#tambien esta inicializando lor metodos
class Operacion:
    def __init__(self):
        self.valor1=int(input("Ingrese primer valor:"))
        self.valor2=int(input("Ingrese segundo valor:"))
        self.sumar()
        self.restar()
        self.multiplicar()
        self.dividir()
    def sumar(self):
        suma=self.valor1+self.valor2
        print("La suma es",suma)
    def restar(self):
        resta=self.valor1-self.valor2
        print("La rersta es",resta)
    def multiplicar(self):
        multi=self.valor1*self.valor2
        print("El producto es",multi)
    def dividir(self):
        divi=self.valor1/self.valor2
        print("La division es",divi)

# bloque principal
operacion1=Operacion()
operacion1.sumar

#problema 2

class Alumnos:
    def __init__(self):
        self.nombres=[]
        self.notas=[]
        self.cargar()#esto lo prebe yo para foezar cargar al inicar
    def menu(self):
        opcion=0
        while opcion!=4:
            print("1- Cargar alumnos")
            print("2- Listar alumnos")
            print("3- Listado de alumnos con notas mayores o iguales a 7")
            print("4- Finalizar programa")
            opcion=int(input("Ingrese su opcion:"))
            if opcion==1:
                self.cargar()
            elif opcion==2:
                self.listar()
            elif opcion==3:
                self.notas_altas()
    def cargar(self):
        for x in range(5):
            nom=input("Ingrese nombre del alumno:")
            self.nombres.append(nom)
            no=int(input("Nota del alumno:"))
            self.notas.append(no)
    def listar(self):
        print("Listado completo de alumnos")
        for x in range(5):
            print(self.nombres[x],self.notas[x])
            print("_____________________")
    def notas_altas(self):
        print("Alumnos con notas superiores o iguales a 7")
        for x in range(5):
            if self.notas[x]>=7:
                print(self.nombres[x],self.notas[x])
            print("_____________________")
# bloque principal
alumnos=Alumnos()
alumnos.menu()

#colaboracion de clases"

class Cliente:
    def __init__(self,nombre):
        self.nombre=nombre
        self.monto=0
    def depositar(self,monto):
        self.monto=self.monto+monto
    def extraer(self,monto):
        self.monto=self.monto-monto
    def retornar_monto(self):
        return self.monto
    def imprimir(self):
        print(self.nombre,"tiene depositado la suma de",self.monto)

class Banco:
    def __init__(self):
        self.cliente1=Cliente("Juan")
        self.cliente2=Cliente("Ana")
        self.cliente3=Cliente("Diego")
    def operar(self):
        self.cliente1.depositar(100)
        self.cliente2.depositar(150)
        self.cliente3.depositar(200)
        self.cliente3.extraer(150)
    def depositos_totales(self):
        total=self.cliente1.retornar_monto() + self.cliente2.retornar_monto() + self.cliente3.retornar_monto()
        print("El total de dinero del banco es:",total)
        self.cliente1.imprimir()
        self.cliente2.imprimir()
        self.cliente3.imprimir()
# bloque principal
banco1=Banco()
banco1.operar()
banco1.depositos_totales()

#problema 2
import random

class Dado:
    def tirar(self):
        self.valor=random.randint(1,6)
    def imprimir(self):
        print("Valor del dado:",self.valor)
    def retornar_valor(self):
        return self.valor
class JuegoDeDados:
    def __init__(self):
        self.dado1=Dado()
        self.dado2=Dado()
        self.dado3=Dado()
    def jugar(self):
        self.dado1.tirar()
        self.dado1.imprimir()
        self.dado2.tirar()
        self.dado2.imprimir()
        self.dado3.tirar()
        self.dado3.imprimir()
        if self.dado1.retornar_valor()==self.dado2.retornar_valor() and self.dado1.retornar_valor()==self.dado3.retornar_valor():
            print("Gano")
        else:
            print("Perdio")
# bloque principal del programa
juego_dados=JuegoDeDados()
juego_dados.jugar()
#otro ejemplo
class Socio:
    def __init__(self):
        self.nombre=input("Ingrese el nombre del socio:")
        self.antiguedad=int(input("Ingrese la antiguedad:"))
    def imprimir(self):
        print(self.nombre,"tiene una antiguedad de",self.antiguedad)
    def retornar_antiguedad(self):
        return self.antiguedad
class Club:
    def __init__(self):
        self.socio1=Socio()
        self.socio2=Socio()
        self.socio3=Socio()
    def mayor_antiguedad(self):
        print("Socio con mayor antiguedad")
        if (self.socio1.retornar_antiguedad()>self.socio2.retornar_antiguedad() and 
            self.socio1.retornar_antiguedad()>self.socio3.retornar_antiguedad()):
                self.socio1.imprimir()
        else:
            if self.socio2.retornar_antiguedad()>self.socio3.retornar_antiguedad():    
                self.socio2.imprimir()
            else:
                self.socio3.imprimir()

# bloque principal
club=Club()
club.mayor_antiguedad()

#HERENCIA!!!

class Persona:
    def __init__(self):
        self.nombre=input("Ingrese el nombre:")
        self.edad=int(input("Ingrese la edad:"))
    def imprimir(self):
        print("Nombre:",self.nombre)
        print("Edad:",self.edad)
class Empleado(Persona):#paso la clase Persona como parametro, que Empleado depende de la clase Persona
    def __init__(self):
        super().__init__()#(super es clase padre, estaría corriendo el init de Persona)
        self.sueldo=float(input("Ingrese el sueldo:"))
    def imprimir(self):
        super().imprimir()
        print("Sueldo:",self.sueldo)
    def paga_impuestos(self):
        if self.sueldo>3000:
            print("El empleado debe pagar impuestos")
        else:
            print("No paga impuestos")
# bloque principal

#persona1=Persona()
#persona1.imprimir()
#print("____________________________")
empleado1=Empleado()
empleado1.imprimir()
empleado1.paga_impuestos()

#Ejercicio 2

class Operacion:
    def __init__(self):
        self.valor1=0
        self.valor2=0
        self.resultado=0
    def cargar1(self):
        self.valor1=int(input("Ingrese primer valor:"))
    def cargar2(self):
        self.valor2=int(input("Ingrese segundo valor:"))
    def mostrar_resultado(self):
        print(self.resultado)
    def operar(self):
        pass  # no hace nada, es para decirle a sus hijos que usen el Operar propio (no hace falta Super)
        #es como que tiene una funcion oprar pero quiere que use la de los hijos
        #siempre se una Super cuando al menos necesito un metodo del padre
        #en este ejercicio no estoy usando ningun metodo del padre, solo los atributos
        # Si no estuviese este operar funcionaría igual, pero es mejor aclaralo por una cuention de lógica
class Suma(Operacion):
    def operar(self):
        self.resultado=self.valor1+self.valor2#no uso Super xq solo uso los parametro y nu metodos
class Resta(Operacion):
    def operar(self):
        self.resultado=self.valor1-self.valor2

# bloque princpipal
suma1=Suma()
suma1.cargar1()
suma1.cargar2()
suma1.operar()
print("La suma de los dos valores es")
suma1.mostrar_resultado()
resta1=Resta()
resta1.cargar1()
resta1.cargar2()
resta1.operar()
print("La resta de los valores es:")
resta1.mostrar_resultado()

#-----------------------------------

class Persona:
    variable=20 #la puedo cambiar desde cualquier instancia

    def __init__(self,nombre):
        self.nombre=nombre
# bloque principal
persona1=Persona("Juan")
persona2=Persona("Ana")
persona3=Persona("Luis")
print(persona1.nombre) # Juan
print(persona2.nombre) # Ana
print(persona3.nombre) # Luis
print(persona1.variable) # 20
Persona.variable=5
print(persona2.variable) # 5
Persona.variable=15 # es como si fuese una variable global, la cambio desde otra instancia
print(persona3.variable) # 5
persona1.variable=8
print(persona3.variable) # 
print(persona1.variable) # 
#otro ejemplo

class Cliente:
    suspendidos=[]
    def __init__(self,codigo,nombre):
        self.codigo=codigo
        self.nombre=nombre
    def imprimir(self):
        print("Codigo:",self.codigo)
        print("Nombre:",self.nombre)
        self.esta_suspendido()
    def esta_suspendido(self):
        if self.codigo in Cliente.suspendidos:
            print("Esta suspendido")
        else:
            print("No esta suspendido")
        print("_____________________________")
    def suspender(self):
        Cliente.suspendidos.append(self.codigo)
# bloque principal
cliente1=Cliente(1,"Juan")
cliente2=Cliente(2,"Ana")
cliente3=Cliente(3,"Diego")
cliente4=Cliente(4,"Pedro")
cliente3.suspender()
cliente4.suspender()
cliente1.imprimir()
cliente2.imprimir()
cliente3.imprimir()
cliente4.imprimir()
print(Cliente.suspendidos)

#Método especiales __str__ __int__
class Persona:
    def __init__(self,nom,ape,edad):
        self.nombre=nom
        self.apellido=ape
        self.edad=edad
    def __str__(self):#metodo especial llamado string
        cadena=self.nombre+","+self.apellido+","+str(self.edad)
        return cadena
    def __int__(self):
        return int(self.edad)
    
    
persona1=Persona("Jose","Rodriguez",8)
print(persona1)

saldo_edad=int(persona1)
print (saldo_edad)

nombre=str(persona1)
print (nombre)

#problema 2

class Familia:
    def __init__(self,padre,madre,hijos=[]):
        self.padre=padre
        self.madre=madre
        self.hijos=hijos
    def __str__(self):
        cadena=self.padre+","+self.madre
        for hi in self.hijos:
            cadena=cadena+","+hi
        return cadena
    def __list
# bloque principal
familia1=Familia("Pablo","Ana",["Pepe","Julio"])
familia2=Familia("Jorge","Carla")
familia3=Familia("Luis","Maria",["marcos"])
print(familia1)
print(familia2)
print(familia3)


#Redefinición de los operadores matemáticos con objetos

class Cliente:
    def __init__(self,nombre,monto):
        self.nombre=nombre
        self.monto=monto
    def __add__(self,objeto2):
        s=self.monto+objeto2.monto
        return s
    
cli1=Cliente('Ana',1200)
cli2=Cliente('Luis',1500)
print("El total depositado por los dos clientes es")
print(cli1+cli2)
print(cli1.monto+cli2.monto)

#creo que con este ejemplo me queda claro 

class Persona:

    def __init__(self,nombre, edad):
        self.nombre=nombre
        self.edad=edad

    def __eq__(self,objeto2):
        if self.edad==objeto2.edad:
            return True
        else:
            return False

    def __ne__(self,objeto2):
        if self.edad!=objeto2.edad:
            return True
        else:
            return False
    def __gt__(self,objeto2):
        if self.edad>objeto2.edad:
            return True
        else:
            return False
    def __ge__(self,objeto2):
        if self.edad>=objeto2.edad:
            return True
        else:
            return False
    def __lt__(self,objeto2):
        if self.edad<objeto2.edad:
            return True
        else:
            return False
    def __le__(self,objeto2):
        if self.edad<=objeto2.edad:
            return True
        else:
            return False
# bloque principal
persona1=Persona('juan',22)
persona2=Persona('ana',22)

#esta usando __eq__(self,objeto2) que es el de la igualdad
#en realidad estoy definiendo cuando dos personas son iguales

if persona1==persona2:
    print("Las dos personas tienen la misma edad.")
else:
    print("No tienen la misma edad.")

    """
#Método especiales __str__ vs __repr__
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"{self.nombre} tiene {self.edad} años"

    def __repr__(self):
        return f"Persona('{self.nombre}', {self.edad})"

p = Persona("Ana", 28)

# print(p) y str(p) llaman a __str__
print(p) 
# Salida: Ana tiene 28 años
p
# Llamar directamente a p en consola o repr(p) llama a __repr__
print (p.edad)
# Salida: Persona('Ana', 28)

#le meto un cambio pata github

#La diferencia principal es el público objetivo. El método __str__ está diseñado para el usuario final
#  (entregando un texto legible y amigable), mientras que __repr__ es para el 
# programador (entregando información exacta y técnica para depurar y recrear el objeto)

#le meto un cambio pata github