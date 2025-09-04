import numpy as np
import math


def rot_x(x:float, y:float, z:float, theta:float):
    '''
    Descripcion Rotar un punto en 3D alrededor del eje X

    Parameters:
        x (float): brief description
        y (float): brief description
        z (float): brief description
        theta (float): brief description

    Returns:
        numpy.array: vector [x',y',z'] ya rotado
    '''
    p = np.array([x,y,z])

    R = np.array([
        [1,0,0],
        [0, math.cos(theta), -math.sin(theta)],
        [0, math.sin(theta), math.cos(theta)]
    ])

    return R @ p

def rot_y(x:float, y:float, z:float, theta:float):
    '''
    Descripcion Rotar un punto en 3D alrededor del eje y

    Parameters:
        x (float): brief description
        y (float): brief description
        z (float): brief description
        theta (float): brief description

    Returns:
        numpy.array: vector [x',y',z'] ya rotado
    '''
    p = np.array([x,y,z])

    R = np.array([
        [math.cos(theta),0, math.sin(theta)],
        [0,1,0],
        [-math.sin(theta),0, math.cos(theta)]
    ])

    return R @ p

def rot_z(x:float, y:float, z:float, theta:float):
    '''
    Descripcion Rotar un punto en 3D alrededor del eje z

    Parameters:
        x (float): brief description
        y (float): brief description
        z (float): brief description
        theta (float): brief description

    Returns:
        numpy.array: vector [x',y',z'] ya rotado
    '''
    p = np.array([x,y,z])

    R = np.array([
        [math.cos(theta), -math.sin(theta), 0],
        [math.sin(theta), math.cos(theta),0],
        [0,0,1]
    ])

    return R @ p


def rotar(x:float, y:float, z:float, theta:float, axis:str):
    '''
    Descripcion: Rota un punto en 3D alrededor del eje (x, y o z).

    Parameters:
        x (float): coordenada X
        y (float): coordenada Y
        z (float): coordenada Z
        theta (float): ángulo en radianes
        axis (str): eje de rotación ('x', 'y' o 'z')

    Returns:
        numpy.array: vector [x', y', z'] ya rotado
    '''
    if axis.lower() == "x":
        return rot_x(x,y,z,theta)
    if axis.lower() == "y":
        return rot_y(x,y,z,theta)
    if axis.lower() == "z":
        return rot_z(x,y,z,theta)
    
    else:
        raise ValueError("Eje inválido. Usa 'x', 'y' o 'z'.")
    

x = float(input("Introduce la coordenada X: "))
y = float(input("Introduce la coordenada Y: "))
z = float(input("Introduce la coordenada Z: "))
theta = float(input("Introduce el ángulo en radianes: "))
axis = input("Introduce el eje de rotación (x, y o z): ")

resultado = rotar(x, y, z, theta, axis)
resultado = np.round(resultado, 3)
resultado[np.abs(resultado) < 1e-10] = 0  # valores muy pequeños se hacen 0
print("Punto rotado:", resultado)