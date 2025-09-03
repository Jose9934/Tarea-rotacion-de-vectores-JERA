import numpy as np

def rot_x(x, y, z, theta):
    '''
    Rota un punto alrededor del eje X por un ángulo theta...

    Parametros:
        x (float): coordenada x del punto a rotar
        y (float): coordenada y del punto a rotar
        z (float): coordenada z del punto a rotar
        theta (float): ángulo de rotación en radianes

    Regresa:
        numpy.array: vector rotado con las nuevas coordenadas [x', y', z']
    '''
    #Crear el vector inicial
    p = np.array([x, y, z])

    #Matriz de rotación alrededor del eje X
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])

    #Producto matricial p' = R*p
    p_rotado = np.dot(R, p)

    return p_rotado

def rot_y(x, y, z, theta):
    '''
    Rota un punto alrededor del eje Y por un ángulo theta...

    Parametros:
        x (float): coordenada x del punto a rotar
        y (float): coordenada y del punto a rotar
        z (float): coordenada z del punto a rotar
        theta (float): ángulo de rotación en radianes

    Regresa:
        numpy.array: vector rotado con las nuevas coordenadas [x', y', z']
    '''
    #Crear el vector inicial
    p = np.array([x, y, z])

    #Matriz de rotación alrededor del eje Y
    R = np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])

    #Producto matricial p' = R*p
    p_rotado = np.dot(R, p)

    return p_rotado

def rot_z(x, y, z, theta):
    '''
    Rota un punto alrededor del eje Z por un ángulo theta.

    Parametros:
        x (float): coordenada x del punto a rotar
        y (float): coordenada y del punto a rotar
        z (float): coordenada z del punto a rotar
        theta (float): ángulo de rotación en radianes

    Regresa:
        numpy.array: vector rotado con las nuevas coordenadas [x', y', z']
    '''
    #Crear el vector inicial
    p = np.array([x, y, z])

    #Matriz de rotación alrededor del eje Z
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])

    #Producto matricial p' = R*p
    p_rotado = np.dot(R, p)

    return p_rotado

def rotar(x, y, z, theta, axis):
    '''
    Rota un punto alrededor del eje especificado por un ángulo theta.

    Parametros:
        x (float): coordenada x del punto a rotar
        y (float): coordenada y del punto a rotar
        z (float): coordenada z del punto a rotar
        theta (float): ángulo de rotación en radianes
        axis (string): eje de rotación; puede tomar valor 'x', 'y' o 'z'

    Regresa:
        numpy.array: vector rotado con las nuevas coordenadas [x', y', z']
    '''
    #Convertir el eje a minúsculas para evitar problemas de mayúsculas
    axis = axis.lower()

    #Llamar a la función correspondiente según el eje
    if axis == 'x':
        return rot_x(x, y, z, theta)
    elif axis == 'y':
        return rot_y(x, y, z, theta)
    elif axis == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'")

#Ejemplo de uso y prueba
if __name__ == "__main__":
    #Punto de prueba
    x, y, z = 1.0, 0.0, 0.0
    theta = np.pi / 2  #90 grados en radianes

    print("Punto original: ({}, {}, {})".format(x, y, z))
    print("Ángulo de rotación: {} radianes ({} grados)".format(theta, np.degrees(theta)))
    print()

    #Prueba de rotación en X
    resultado_x = rot_x(x, y, z, theta)
    print("Rotación en X: {}".format(resultado_x))

    #Prueba de rotación en Y
    resultado_y = rot_y(x, y, z, theta)
    print("Rotación en Y: {}".format(resultado_y))

    #Prueba de rotación en Z
    resultado_z = rot_z(x, y, z, theta)
    print("Rotación en Z: {}".format(resultado_z))
    print()

    #Prueba de la función wrapper
    print("Usando la función rotar:")
    print("Rotación en X: {}".format(rotar(x, y, z, theta, 'x')))
    print("Rotación en Y: {}".format(rotar(x, y, z, theta, 'y')))
    print("Rotación en Z: {}".format(rotar(x, y, z, theta, 'z')))
