# -*- coding: utf-8 -*-
"""
Created on Sat Jun  7 20:39:13 2025

@author: rober
"""

"""ESTRATEGIA DE DISPARADOR"""

"""Tomando un factor de descuento en [9/17, 1), comparamos el beneficio que obtiene la Empresa 1 en el caso de que coopere
durante todo el juego con el beneficio en el caso de que se desvíe en una etapa, sea la que sea- La empresa 1 debe obtener un
beneficio menor si se desvía.

Gráfico 1: fijado δ, vemos como varía el beneficio en función de la etapa en la que se desvíe la Empresa 1. 

δ = 0.7 > 9 / 17

Línea azul: muestra los beneficios obtenidos por la Empresa 1 en caso de que coopere durante todo el juego.
Línea roja: muestra los beneficios obtenidos por la Empresa 1 en caso de que se desvíe en una etapa. """

def demanda_lineal(a, q1, q2):
    Q = q1 + q2
    P = max(0, a - Q)
    return P

def beneficio(a, c, q1, q2):
    """
    Devuelve la tupla (π1, π2)
    """
    P = demanda_lineal(a, q1, q2)
    pi1 = (P - c) * q1
    pi2 = (P - c) * q2
    return pi1, pi2

def cantidad_equilibrio(a, c):
    """
    Devuelve la cantidad de Cournot (penalización)
    """
    q = (a - c) / 3
    return q


def cantidad_colusion(a, c):
    """
    Devuelve la cantidad de cooperación (colusión)
    """
    q = (a - c) / 4
    return q


def cantidad_desviacion(a, c, q_otra):
    """
    Calcula la mejor respuesta de una empresa si la otra produce q_otra.
    """
    q = (a - c - q_otra) / 2
    return q

def juego_infinito_grimtrigger(tol,delta,a ,c,desviacion=None): 
    """
    Estrategia Grim trigger para infinitas etapas
    """
    historial = []
    ben_acum = [0, 0]

    q_col = cantidad_colusion(a, c)
    q_eq = cantidad_equilibrio(a, c)

    acciones_q1 = []
    acciones_q2 = []

    castigo = False
    
    dif1=tol+1
    dif2=tol+1
    
    t=0

    while dif1>tol and dif2>tol:
        # Ver si se aprieta el gatillo        
        if t>0:
            if acciones_q1[-1] != q_col or acciones_q2[-1] != q_col:
                castigo = True

        # Desviación puntual de empresa 1
        if desviacion is not None and t == desviacion:
            q1 = cantidad_desviacion(a, c, q_col)
            q2 = q_col

        else:
            if castigo:
                q1 = q_eq
                q2 = q_eq
            else:
                q1 = q_col
                q2 = q_col

        acciones_q1.append(q1)
        acciones_q2.append(q2)
        
        
        pi1, pi2 = beneficio(a, c, q1, q2)
        descuento = delta ** t
        pi1_desc = descuento * pi1
        pi2_desc = descuento * pi2
        ben_acum[0] += pi1_desc
        ben_acum[1] += pi2_desc
        ben_acum1 = ben_acum[0]
        ben_acum2 = ben_acum[1]
        
        historial.append((t + 1, q1, q2, ben_acum1, ben_acum2, pi1_desc, pi2_desc))
        
        dif1 = pi1_desc
        dif2 = pi2_desc
        
        t+=1
    if desviacion is not None and desviacion > t: 
        print(f"Para la tolerancia: {tol}, no se alcanza la etapa {t+1}")

    return historial, ben_acum

tol = 1e-6
delta = 0.7
a = 100
c = 10

import matplotlib.pyplot as plt
import numpy as np

# Valores de t
t_vals1 = np.arange(1, 20)  # t = 1, 2, ..., 15

# Calcular beneficio para cada t
beneficio_vals1 = [juego_infinito_grimtrigger(tol,delta,a ,c,desviacion=None)[1][0] for t in t_vals1]
beneficio_vals2 = [juego_infinito_grimtrigger(tol,delta,a ,c,desviacion=t)[1][0] for t in t_vals1]

# Graficar
plt.figure(figsize=(8, 5))
plt.plot(t_vals1, beneficio_vals1, marker='o', linestyle='-', color='blue', label="Beneficio cuando no hay desvío")
plt.plot(t_vals1, beneficio_vals2, marker='o', linestyle='-', color='red', label="Beneficio cuando hay desvío")

# Estética del gráfico
plt.title("Beneficio en función de la etapa de desvío")
plt.xlabel("t (etapa de desvío)")
plt.ylabel("Beneficio")
plt.grid(True)
plt.legend()
plt.xticks(t_vals1)  # marcas en los puntos naturales
plt.show()

"""Explicación: Se puede observar cómo la diferencia entre los beneficios que se producen en las situaciones descritas será menor
si la etapa de desviación es más tardía hasta que se estabiliza aproximadamente en t = 20"""

"""Gráfico 2: Fijada la etapa de desviación comparemos la variación del beneficio en función del factor de descuento
en función de si la Empresa 1 produce una desviación, o coopera durante todo el juego.

t = 3 

Línea azul: Beneficio de la Empresa 1 en función del factor de descuento cuando no produce ninguna desviación
Línea roja: Beneficio de la Empresa 1 en función del factor de descuento cuando esta se desvía en t = 3 """

tol = 1e-6
t = 3
a = 100
c = 10

import matplotlib.pyplot as plt
import numpy as np

delta_vals1= np.linspace(9/17, 0.99, 100)

#Calcular beneficios para cada δ
beneficio_vals3 = [juego_infinito_grimtrigger(tol,delta,a ,c,desviacion=None)[1][0] for delta in delta_vals1]
beneficio_vals4 = [juego_infinito_grimtrigger(tol,delta,a ,c,desviacion=t)[1][0] for delta in delta_vals1]

#Graficar
plt.figure(figsize=(8, 5))
plt.plot(delta_vals1, beneficio_vals3, color='blue', label="Beneficio cuando no hay desvío")
plt.plot(delta_vals1, beneficio_vals4, color='red', label="Beneficio cuando se desvía en t = 4")

# Estética del gráfico
plt.title("Beneficio en función del factor de descuento")
plt.xlabel("δ")
plt.ylabel("Beneficio")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

"""Explicación: se puede observar que el hecho de que variemos el factor de descuento no hace que varíe mucho
la forma de la función. Como es de esperar, el beneficio cuando ambas empresas coooperan durante todas las etapas 
es mayor que en el caso de que la Empresa 1 se desvía en t = 4, pero esta diferencia no parece ser muy notable hasta que 
δ = 0.8. No obstante, veamos el gráfico-- Gráfico 3 --que muestra la evolución de esta diferencia a medida que aumenta el factor de
descuento, y observemos que es más notable de lo que se puede percibir en este último gráfico. 
"""
delta_vals2= np.linspace(9/17, 0.8, 100)

#Calcular beneficios para cada δ
beneficio_vals5 = [juego_infinito_grimtrigger(tol,delta,a ,c,desviacion=None)[1][0] for delta in delta_vals2]
beneficio_vals6 = [juego_infinito_grimtrigger(tol,delta,a ,c,desviacion=t)[1][0] for delta in delta_vals2]

lista1 = np.array(beneficio_vals5)
lista2 = np.array(beneficio_vals6)

resultado = lista1 - lista2
diferencia=resultado.tolist()

plt.figure(figsize=(8, 5))
plt.plot(delta_vals2, diferencia, label='Diferencia de beneficios', color='green')
plt.xlabel('δ')
plt.ylabel('Diferencia de beneficios')
plt.title('Diferencia de beneficios cuando δ>=9/17')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

"""Explicación: cuando δ es cercano a 9 / 17, la diferencia es prácticamente imperceptible. No es hasta aproximadamente
δ = 0.8 que esta diferencia comienza a ser notable. En particular, cuando delta = 0.99 hay una diferencia de más de 10000. 
Es decir, para un factor de descuento tan cercano a 1, si la Empresa 1 coopera en vez de desviarse puede obtener 10000
más de beneficio con respecto a la situación en la que produjese una desviación en t = 4. 
Por ejemplo, no es hasta cerca de δ = 0.7 que la diferencia es mayor de 50 y aproximadamente en δ = 0.755 que es mayor de 100 
-- Gráfico 4"""

"""Gráfico 5: muestra la relación existente entre δ y q_col. El mínimo δ que se obtiene por el Teorema de Friedman para
asegurar un EPS del duopolio de Cournot repetido infinitamente bajo una estrategia de disparador depende únicamente de 
la q_col definida para la estrategia cuando establecemos como cantidad de castigo la de equilibrio. El siguiente gráfico
muestra la variación del mínimo factor de descuento para obtener un EPS según la cantidad de colusión fijada cuando se sigue
una estrategia de disparador."""

"""La siguiente función obtiene el valor del mínimo δ para obtener un EPS en función de q_col"""

def min_delta_grim_trigger_q_coop(a, c, q_coop):
    # Ganancia si ambas cooperan
    pi_coop = q_coop * (a - 2*q_coop - c)

    # Mejor respuesta a q_coop: desviación unilateral
    q_desv = (1 / 2)*(a - c - q_coop)
    pi_desv = q_desv * (a - q_desv - q_coop - c)

    # Castigo para siempre 
    q_eq = (a - c) / 3
    pi_eq = q_eq * (a - 2*q_eq - c)

    # Condición para EPS grim trigger
    if pi_eq == pi_desv:
        print(q_eq,q_desv)
        return 1.0 # Solo sería sostenible si delta = 1
    delta_min = (pi_coop - pi_desv) / (pi_eq - pi_desv)
    
    # Asegurarse de que esté en [0,1]
    return max(0, min(delta_min, 1))

import numpy as np
import matplotlib.pyplot as plt

# Rango de q_col
q_vals1 = np.linspace(22.5, 29.9, 100)
delta_vals3=[]

for q in q_vals1:
    delta_vals3.append(min_delta_grim_trigger_q_coop(a, c, q))

# Graficar
plt.figure(figsize=(8, 5))
plt.plot(q_vals1, delta_vals3, label='δ mínimo', color='orange')
plt.xlabel('Cantidad de colusión (q_col)')
plt.ylabel('δ mínimo')
plt.title('Relación entre q_col y el δ mínimo para la estrategia de disparador')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


"""Sabemos que cuando δ está en [9 / 17, 1) se obtiene un mayor beneficio al producir qm/2 que q*(δ). 
Veamos a continuación un gráfico-- Gráfico 6--que lo muestra

Línea azul: muestra el beneficio obtenido por la Empresa 1 en función de δ en el caso de que ambas empresas cooperen durante 
todas las etapas cuando la estrategia se define para q_col = qm/2 = a -c / 4
Línea roja: muestra el beneficio obtenido por la Empresa 1 en función de δ en el caso de que ambas empresas cooperen durante 
todas las etapas cuando la estrategia se define para q_col = q*(δ)"""

"""La siguiente función carateriza q*(δ)"""
def cantidad_colusion_q_star(a, c, delta): 
    q = (a - c)* ((5 * delta - 9) / (3 * (delta - 9)))
    return q

def juego_infinito_grimtrigger_q_star(tol,delta,a,c,desviacion=None): 
    """
    Estrategia grim trigger para infinitas etapas
    """
    historial = []
    ben_acum = [0, 0]

    q_col = cantidad_colusion_q_star(a, c, delta) #Cambiamos q_col
    q_eq = cantidad_equilibrio(a, c)

    acciones_q1 = []
    acciones_q2 = []

    castigo = False
    
    dif1=tol+1
    dif2=tol+1
    
    t=0

    while dif1>tol and dif2>tol:
        # Ver si se aprieta el gatillo        
        if t>0:
            if acciones_q1[-1] != q_col or acciones_q2[-1] != q_col:
                castigo = True

        # Desviación puntual de empresa 1
        if desviacion is not None and t == desviacion:
            q1 = cantidad_desviacion(a, c, q_col)
            q2 = q_col
            print(f"La empresa 1 se desvía en la etapa {t+1}")

        else:
            if castigo:
                q1 = q_eq
                q2 = q_eq
            else:
                q1 = q_col
                q2 = q_col

        acciones_q1.append(q1)
        acciones_q2.append(q2)
        
        
        pi1, pi2 = beneficio(a, c, q1, q2)
        descuento = delta ** t
        pi1_desc = descuento * pi1
        pi2_desc = descuento * pi2
        ben_acum[0] += pi1_desc
        ben_acum[1] += pi2_desc
        ben_acum1 = ben_acum[0]
        ben_acum2 = ben_acum[1]
        historial.append((t + 1, q1, q2, ben_acum1, ben_acum2, pi1_desc, pi2_desc))
        
        dif1 = pi1_desc
        dif2 = pi2_desc
        
        t+=1
    if desviacion is not None and desviacion > t: 
        print(f"Para la tolerancia: {tol}, no se alcanza la etapa {t+1}")

    return historial, ben_acum

import matplotlib.pyplot as plt
import numpy as np

delta_vals4=np.linspace(9/17, 0.99, 100)

beneficio_vals7=[]
beneficio_vals8=[]

for delta in delta_vals4:
    beneficio_vals7.append(juego_infinito_grimtrigger(tol,delta,a ,c,desviacion=None)[1][0])
    beneficio_vals8.append(juego_infinito_grimtrigger_q_star(tol,delta,a,c,desviacion=None)[1][0])

plt.figure(figsize=(8, 5))
plt.plot(delta_vals4, beneficio_vals7, label='Beneficio cuando se emplea la mitad de la cantidad de monopolio', color='blue')
plt.plot(delta_vals4, beneficio_vals8, label='Beneficio cuando se emplea q*(δ)', color='red')
plt.xlabel('δ')
plt.ylabel('Beneficio')
plt.title('Comparación de beneficios de una Empresa cuando δ>=9/17 en función de si emplea qm/2 o q*(δ)')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

"""Veamos el gráfico--Grafico 7-- que muestra la diferencia entre los dos beneficios en función de δ"""
lista3 = np.array(beneficio_vals7)
lista4 = np.array(beneficio_vals8)

resultado = lista3 - lista4
diferencia=resultado.tolist()

plt.figure(figsize=(8, 5))
plt.plot(delta_vals4, diferencia, label='Diferencia de beneficios', color='green')
plt.xlabel('δ')
plt.ylabel('Diferencia de beneficios')
plt.title('Diferencia de beneficios cuando δ>=9/17')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

"""Aunque parezca una coincidencia con la comparación de beneficios en función del factor de descuento según hubiera una 
desviación en t = 4 o no la hubiera, este gráfico es diferente. Muestra la diferencia de una situación en la que existe cooperación
en todas las etapas para las líneas azul y roja, solo que en un caso se emplea qm/2 como cantidad de colusión, y en el otro 
se emplea q*(δ). De igual manera, aunque en el Gráfico 6 no parezca que exista mucha diferencia entre los beneficios según
δ se hace más grande, es claro por el Gráfico 7 que la diferencia es exponencial."""

"""Veamos ahora el gráfico que muestra el beneficio obtenido en función de la cantidad de colusión escogida, cuando 
ambas empresas deben escoger la misma cantidad a producir"""

def ben_con(a, c, q):
    pi = q*(a-c-2*q)
    return pi

import numpy as np
import matplotlib.pyplot as plt

a = 100
c = 10

q_vals = np.linspace(0, (a-c)/2, 100)

ben_vals=[]
for q in q_vals: 
    ben_vals.append(ben_con(a, c, q))
    
# Graficar
plt.figure(figsize=(8, 5))
plt.plot(q_vals, ben_vals, linestyle='-', color='red', label="Beneficio")


# Estética del gráfico
plt.title("Beneficio en función de qcol, a=100, c=10")
plt.xlabel("q_col")
plt.ylabel("Beneficio")
plt.grid(True)
plt.legend()
plt.show()

"""ESTRATEGIA DE PALO Y ZANAHORIA"""

"""Gráfico 8: Región factible para la estrategia de palo y zanahoria. El área coloreada incluye todos los pares (q_col, q_pen)
tales que verifican las condiciones de sostenibilidad y credibilidad simultáneamente para δ = 9 / 32"""

import numpy as np
import matplotlib.pyplot as plt

# Parámetros
a = 100
c = 10
delta = 9 / 32

# Rango de valores para x e y
x_vals = np.linspace(0, 50, 400)
y_vals = np.linspace(0, 50, 400)
X, Y = np.meshgrid(x_vals, y_vals)

# Función de utilidad intermedia
def profit(z):
    return z * (a - c - 2*z)

# Lados izquierdo de las desigualdades
lhs = delta * (profit(X) - profit(Y))

# Lados derecho de las desigualdades
rhs1 = ((a - c - X)**2) / 4 - profit(X)
rhs2 = ((a - c - Y)**2) / 4 - profit(Y)

# Regiones que cumplen las restricciones
region1 = lhs >= rhs1
region2 = lhs >= rhs2
region_total = region1 & region2

# Gráfico
plt.figure(figsize=(8, 6))
plt.contourf(X, Y, region_total.astype(int), levels=[0.5, 1], colors=["lightblue"], alpha=0.6)

# Opcional: dibujar curvas de las restricciones por separado
plt.contour(X, Y, lhs - rhs1, levels=[0], colors='blue', linestyles='--', linewidths=1.5)
plt.contour(X, Y, lhs - rhs2, levels=[0], colors='green', linestyles='--', linewidths=1.5)

# Estética
plt.xlabel("q_col")
plt.ylabel("q_pen")
plt.title(f"Región factible para δ = {delta}, a = {a}, c = {c}")
plt.grid(True)
plt.axline((0, 0), slope=1, color='gray', linestyle=':', linewidth=1)
plt.show()

"""Veamos a continuación la creación de un gif que muestra la variación de la región factible en función de la varación de δ"""

import numpy as np
import matplotlib.pyplot as plt
import imageio.v2 as imageio
import os

a = 100
c = 10
delta_vals = np.linspace(9/32, 1, 30)  # 30 frames entre 9/32 y 1


x_vals = np.linspace(0, 50, 400)
y_vals = np.linspace(0, 50, 400)
X, Y = np.meshgrid(x_vals, y_vals)


def profit(z):
    return z * (a - c - 2*z)

# Carpeta temporal para guardar los frames
folder = "frames_delta"
os.makedirs(folder, exist_ok=True)


# Generar los frames
filenames = []

for i, delta in enumerate(delta_vals):
    lhs = delta * (profit(X) - profit(Y))
    rhs1 = ((a - c - X)**2) / 4 - profit(X)
    rhs2 = ((a - c - Y)**2) / 4 - profit(Y)

    region1 = lhs >= rhs1
    region2 = lhs >= rhs2
    region_total = region1 & region2

    # Crear la figura
    plt.figure(figsize=(6, 5))
    plt.contourf(X, Y, region_total.astype(int), levels=[0.5, 1], colors=["lightblue"], alpha=0.7)
    plt.contour(X, Y, lhs - rhs1, levels=[0], colors='blue', linestyles='--', linewidths=1)
    plt.contour(X, Y, lhs - rhs2, levels=[0], colors='green', linestyles='--', linewidths=1)

    plt.xlabel("q_col")
    plt.ylabel("q_pen")
    plt.title(f"Región factible en función de δ = {delta:.3f}")
    plt.grid(True)
    plt.xlim(0, 50)
    plt.ylim(0, 50)
    
    # Guardar frame
    filename = f"{folder}/frame_{i:03d}.png"
    plt.savefig(filename, dpi=100)
    plt.close()
    filenames.append(filename)


# Crear el GIF animado

gif_filename = "region_factible_delta.gif"
with imageio.get_writer(gif_filename, mode='I', duration=0.15) as writer:
    for filename in filenames:
        image = imageio.imread(filename)
        writer.append_data(image)

"""Gráfico 9: Supongamos que la Empresa 1 decide desviarse una vez de la fase de colusión. Veamos la comparación de
beneficios de las empresas si la Empresa 1 se desvía cada vez en una etapa más tardía cuando fijamos δ = 9 / 32 y 
empleamos las cantidades límite de colusión y penalización (aquellas que calculamos obtuvimos en función de δ) 

Línea azul: Beneficio obtenido por la Empresa 1 en función de la etapa en la que se desvía
Línea roja: Beneficio obtendio por la Empresa 2 en función de la etapa en la que se desvía la Empresa 1"""

###FUNCIONES AUXILIARES
def demanda_lineal(a, q1, q2):
    Q = q1 + q2
    P = max(0, a - Q)
    return P

#2 Función beneficio
def beneficio(a, c, q1, q2):
    """
    Devuelve la tupla (π1, π2)
    """
    P = demanda_lineal(a, q1, q2)
    pi1 = (P - c) * q1
    pi2 = (P - c) * q2
    return pi1, pi2

#3 Función q_eq
def cantidad_penalizacion_optima(a, c, delta):
    """
    Devuelve la cantidad óptima de penalización
    """
    q = (1 / 27) * (9 + 8 * delta) * (a - c)
    return q

#4 Función q_col
def cantidad_colusion_optima(a, c, delta):
    """
    Devuelve la cantidad óptima de colusión
    """
    q = (1 / 27) * (9 - 8 * delta) * (a - c)
    return q

#5 Función q_desv
def cantidad_desviacion(a, c, q_otra):
    """
    Calcula la mejor respuesta de una empresa si la otra produce q_otra.
    """
    q = (a - c - q_otra) / 2
    return q
###
"""A continuación, se presenta una función que simula el duopolio de cournot repetido infinitamente 
cuando ambas empresas emplean una estrategia stick and carrot de la siguiente manera: 
    
·En t = 1, producir la cantidad de colusión

·En t, producir la cantidad de colusión si en las t - 1 etapas anteriores la otra empresa produjo 
la cantidad de colusión

·Si en la etapa t-1, ambas empresas produjeron la cantidad de penalización, producir la cantidad de 
colusión en la etapa t 

·En cualquier otro caso, producir la cantidad de penalización. 

En esta función, se contempla únicamente el caso en que la empresa 1 se desvía en la fase de colusión. 
En la fase de penalización, ambas empresas producirán la cantidad qdesv y tras esta, ambas volverán a producir
la cantidad de colusión el resto del juego

"""

def juego_infinito_stick_and_carrot(tol, delta, a, c, q_col, q_pen, q_desv, desviacion=None):
    """
    Estrategia stick & carrot para infinitas etapas
    """
    historial = []
    ben_acum = [0, 0]

    acciones_q1 = []
    acciones_q2 = []
    
    dif1=tol+1
    dif2=tol+1
    
    t=0

    while dif1>tol and dif2>tol:
        # Empresa 1
        if desviacion is not None and t == desviacion:
            q1 = q_desv  # Desviación
            print(f" Empresa 1 se desvía en la etapa {t + 1}")
        elif t == 0:
            q1 = q_col
        elif acciones_q1[-1] == acciones_q2[-1] and acciones_q1[-1] in [q_col, q_pen]:
            q1 = q_col
        else:
            q1 = q_pen

        # Empresa 2 (no se desvía)
        if t == 0:
            q2 = q_col
        elif acciones_q1[-1] == acciones_q2[-1] and acciones_q2[-1] in [q_col, q_pen]:
            q2 = q_col
        else:
            q2 = q_pen

        acciones_q1.append(q1)
        acciones_q2.append(q2)

        pi1, pi2 = beneficio(a, c, q1, q2)
        descuento = delta ** t
        pi1_desc = descuento*pi1
        pi2_desc = descuento*pi2
        ben_acum[0] += pi1_desc
        ben_acum[1] += pi2_desc
        ben_acum1 = ben_acum[0]
        ben_acum2 = ben_acum[1]
        historial.append((t + 1, q1, q2, pi1_desc, pi2_desc, ben_acum1, ben_acum2))
        
        dif1=pi1_desc
        dif2=pi2_desc
        
        t+=1
    if desviacion is not None and desviacion > t: 
        print(f"Para la tolerancia: {tol}, no se alcanza la etapa {t+1}")

    return historial, ben_acum

tol = 1e-6
delta = 9 / 32
a = 100
c = 10
q_col = cantidad_colusion_optima(a, c, delta)
q_pen = cantidad_penalizacion_optima(a, c, delta)
q_desv =cantidad_desviacion(a, c, q_col)

import matplotlib.pyplot as plt
import numpy as np

# Valores de t
t_vals2 = np.arange(1, 10)  # t = 1, 2, ..., 20

# Calcular beneficio para cada t
beneficio_vals9 = [juego_infinito_stick_and_carrot(tol, delta, a, c, q_col, q_pen, q_desv, desviacion=t)[1][0] for t in t_vals2]
beneficio_vals10 = [juego_infinito_stick_and_carrot(tol, delta, a, c, q_col, q_pen, q_desv, desviacion=t)[1][1] for t in t_vals2]
# Graficar
plt.figure(figsize=(8, 5))
plt.plot(t_vals2, beneficio_vals9, marker='o', linestyle='-', color='blue', label="Beneficio Empresa 1")
plt.plot(t_vals2, beneficio_vals10, marker='o', linestyle='-', color='red', label="Beneficio Empresa 2")

# Estética del gráfico
plt.title("Beneficio en función de la etapa de desvío")
plt.xlabel("t (etapa de desvío)")
plt.ylabel("Beneficio")
plt.grid(True)
plt.legend()
plt.xticks(t_vals2)  # marcas en los puntos naturales
plt.show()

"""Observaciones: se observa que independientemente de la etapa en la que se desvíe la Empresa 1, esta obtendrá siempre el 
mismo beneficio. Además, observamos también que cuanto más tardía sea la desviación, mayor será el beneficio de la Empresa 2,
que obtiene un menor beneficio que el de la Empresa 1 ya que se encarga de penalizarla. Dado que están aplicando las
cantidades de colusión y penalización límite, la Empresa 1 obtendrá el mismo beneficio si se desvía que si no lo hace, por
lo que no existiría una razón por la que prefiriese hacerlo para su propio beneficio"""

"""A continuación, veamos un gráfico --Gráfico 10-- en el que se muestra la comparación de beneficios entre las Empresas 1 y 2
cuando no emplean cantidades de colusión y penalización límite, sino otras que sean factibles. En este caso, veamos también como varía la diferencia de 
beneficios entre ambas empresas en función de si el desvío se produce cada vez en una etapa más tardía

Línea azul: beneficio de la Empresa 1 cuando emplea q_col = 25 y q_pen = 36
Linea rioja: beneficio de la Empresa 2 cuando emplea q_col = 25 y q_pen = 36"""

"""Nota: Observando la región factible cuando δ = 9 / 32, escogemos q_col = 25 y q_pen = 36, que serán factibles"""
tol = 1e-6
delta=9 / 32
delta = 0.7
a = 100
c = 10
q_col = 25
q_pen = 36
q_desv =cantidad_desviacion(a, c, q_col)

import matplotlib.pyplot as plt
import numpy as np

# Valores de t
t_vals3 = np.arange(1, 10)  # t = 1, 2, ..., 20

# Calcular beneficio para cada t
beneficio_vals11 = [juego_infinito_stick_and_carrot(tol, delta, a, c, q_col, q_pen, q_desv, desviacion=t)[1][0] for t in t_vals3]
beneficio_vals12 = [juego_infinito_stick_and_carrot(tol, delta, a, c, q_col, q_pen, q_desv, desviacion=t)[1][1] for t in t_vals3]
beneficio_vals13 = [juego_infinito_stick_and_carrot(tol, delta, a, c, q_col, q_pen, q_desv, desviacion=None)[1][0] for t in t_vals3]
# Graficar
plt.figure(figsize=(8, 5))
plt.plot(t_vals3, beneficio_vals11, marker='o', linestyle='-', color='blue', label="Beneficio Empresa 1")
plt.plot(t_vals3, beneficio_vals12, marker='o', linestyle='-', color='red', label="Beneficio Empresa 2")
plt.plot(t_vals3, beneficio_vals13, marker='o', linestyle='-', color='green', label="Beneficio en caso de cooperar")

# Estética del gráfico
plt.title("Beneficio en función de la etapa de desvío")
plt.xlabel("t (etapa de desvío)")
plt.ylabel("Beneficio")
plt.grid(True)
plt.legend()
plt.xticks(t_vals3)  # marcas en los puntos naturales
plt.show()

"""Observaciones: se puede apreciar que en este caso, el beneficio de la Empresa 1 sí varía en función de la 
etapa de desvío que escoja. Al no emplear las cantidades de colusión y penalización límite, la penalización por 
desviarse en cualquiera de las primeras cuatro etapas surte efecto. En este caso, al emplear un factor de descuento 
tan pequeño, la diferencia entre el beneficio que la Empresa 1 obtiene en este caso y el anterior no es de más de 30.
Por otro lado, el beneficio de la Empresa 2 no ha variado en función de la etapa de desviación con respecto al anterior caso.
Veamos qué ocurre si tomamos un factor de descuento mayor, como  δ = 0.7 (Nota: las mismas q_col y q_pen son factibles
en este caso). Exponemos en el mismo gráfico -- Gráfico 11-- en verde la línea correpondiente al beneficio que hubieran obtenido ambas en caso
de haber cooperado durante todas las etapas. """

"""Observaciones: como se puede observar, al emplear un mayor factor de descuento, los beneficios con mayores, y por tanto, 
las penalizaciones también son mayores. En este caso, la Empresa 1 gana más de 100 de beneficio extra por cooperar que por no
hacerlo. También se puede observar que la diferencia de beneficio entre las empresas ya no se estabiliza inmediatamente en función
de si la etapa de desviación es más tardía."""
