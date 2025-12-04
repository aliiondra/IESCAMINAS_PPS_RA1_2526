def cifrado_cesar(texto, clave):
    resultado = ""
    for char in texto:
        if 'A' <= char <= 'Z':
            start = ord('A')
        elif 'a' <= char <= 'z':
            start = ord('a')
        else:
            resultado += char
            continue

        cifrado = chr((ord(char) - start + clave) % 26 + start)
        resultado += cifrado
    return resultado

def descifrado_cesar(texto_cifrado, clave):
    return cifrado_cesar(texto_cifrado, -clave)

if __name__ == '__main__':
    mensaje = "Hola Mundo"
    clave = 3
    cifrado = cifrado_cesar(mensaje, clave)
    descifrado = descifrado_cesar(cifrado, clave)
    print(f"Original: {mensaje}")
    print(f"Cifrado: {cifrado}")
    print(f"Descifrado: {descifrado}")