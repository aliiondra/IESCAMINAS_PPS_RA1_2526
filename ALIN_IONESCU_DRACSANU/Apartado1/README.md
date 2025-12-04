# Apartado 1: Aplicación criptográfica y pruebas unitarias 

## Objetivos
1.  Desarrollo de una aplicación sencilla en Python.
2.  Implementación de pruebas unitarias para verificar la lógica de la aplicación.

---

## 1. Archivos Entregados

| Archivo | Descripción | Lenguaje |
| :--- | :--- | :--- |
| `cifrado.py` | Contiene las funciones principales de cifrado y descifrado. | Python |
| `test_cifrado.py` | Contiene la suite de 4 pruebas unitarias utilizando el módulo `unittest`. | Python |

## 2. Descripción de la aplicación (`cifrado.py`)

### Concepto: Cifrado César
La aplicación implementa el Cifrado César, un ejemplo clásico de criptografía por sustitución. El proceso consiste en reemplazar cada letra del mensaje por otra letra que se encuentra un número fijo de posiciones más adelante en el alfabeto.

### Lógica del Código
* **Modelo de Ejecución:** El código se ejecuta mediante un Intérprete de Python.
* **Elementos Básicos:** El código fuente utiliza:
    * **Funciones** (`cifrado_cesar`, `descifrado_cesar`) para estructurar la lógica.
    * **Estructuras de Control** (`for char in texto`, `if/elif/else`) para iterar sobre el mensaje y aplicar la lógica de cifrado.
    * **Funciones de Caracteres** (`ord()` y `chr()`) junto con la aritmética modular (`% 26`) para realizar el desplazamiento cíclico de las letras.
* **Descifrado:** La función `descifrado_cesar` simplemente llama a `cifrado_cesar` usando la clave en negativo, lo que invierte el desplazamiento.

---

## 3. Ejecución y Pruebas de Software

### 3.1. Ejecución de la Aplicación
Para ver una demostración en vivo del cifrado y descifrado:

1.  Asegúrese de tener Python 3 instalado en su sistema.
2.  Navegue a la carpeta `Apartado1`.
3.  Ejecute el archivo principal:
    ```python cifrado.py```

### 3.2. Ejecución de las Pruebas Unitarias
Las pruebas unitarias  verifican la lógica interna de las funciones, asegurando que cada "unidad" de código se comporte correctamente bajo condiciones específicas.

1.  Asegúrese de estar en la carpeta `Apartado1`.
2.  Ejecute el archivo de pruebas:
    ```python test_cifrado.py```

---

## 4. Descripción de los tests

| Test | Objetivo y funcionalidad |
| :--- | :--- |
| `test_cifrado_basico` | Verifica la transformación básica de letras minúsculas. |
| `test_descifrado_basico` | Prueba la reversibilidad del proceso. Verifica que el descifrado sea el inverso exacto del cifrado. |
| `test_mayusculas_y_espacios` | Verifica la correcta manipulación de caracteres no alfabéticos (espacios, signos, puntuación) y la conservación del formato (mayúsculas/minúsculas). | 
| `test_desplazamiento_circular` | Verifica la función de desplazamiento circular.  Esto segura que al cifrar letras al final del alfabeto, la cuenta se reinicie correctamente. |