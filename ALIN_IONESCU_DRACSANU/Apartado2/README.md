# Apartado 2: Script en Bash (2 Puntos)

## Objetivos
1.  Escribir un script en Bash para automatizar la recopilación de información del sistema.

---

## 1. Archivos Entregados

| Archivo | Descripción | Lenguaje |
| :--- | :--- | :--- |
| `info_sistema.sh` | El *script* ejecutable que obtiene la MAC, el Sistema Operativo, el nombre del equipo y el usuario. | Bash |


### 2.1. Extracción de la Dirección MAC

```MAC=$(ip a | grep -oE '([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}' | head -n 1)```

| Comando | Explicación |
| :--- | :--- |
| `ip a` |Muestra la configuración de las interfaces de red del equipo. Es la fuente inicial de la dirección MAC. |
| `grep -oE '...'` | Utiliza una expresión regular (RegEx) para extraer únicamente el patrón que coincide con el formato MAC. |
| `-o` | Garantiza que solo se capture la dirección MAC. |
| `-E` | Permite la sintaxis extendida de RegEx. |
| `head -n 1` | Selecciona solo la primera dirección MAC encontrada. Garantiza un único resultado para la asignación de la variable. |

### 2.2. Extracción del Sistema Operativo
```OS=$(cat /etc/os-release | grep PRETTY_NAME | cut -d '=' -f 2 | tr -d '"')```

| Comando | Explicación |
| `cat /etc/os-release` | Lee el contenido del archivo de configuración estándar que contiene el nombre del Sistema Operativo. | 
| `grep PRETTY_NAME` | Aísla la línea que contiene el nombre legible y completo del SO. |
| `.cut -d '=' -f 2` | Divide la línea usando el símbolo = como delimitador y extrae el valor. |
| `tr -d '"'` | Elimina las comillas (") que envuelven el nombre, obteniendo un texto limpio. |

### 2.3. Nombre del Equipo y Usuario
```HOSTNAME=$(hostname)```
```USUARIO=$(whoami)```

### 3. Ejecución del Script

El script debe ejecutarse en un entorno compatible con Bash y comandos de sistema Linux/Unix, como WSL (Subsistema de Windows para Linux).

### 3.1. Pasos de Ejecución

1. Abre la terminal y navega a la carpeta Apartado
2. Asegúrate de tener permisos de ejecución: ```chmod +x info_sistema.sh```
3. Ejecuta el script: ```./info_sistema.sh```

### 3.2. Salida Esperada
El script mostrará un único mensaje con todos los datos recopilados:
==========================================================
  - MAC del Equipo:        [DIRECCION_MAC_AQUI]                    
  - Sistema Operativo:     [NOMBRE_COMPLETO_DEL_SO]
  - Nombre del Host:       [NOMBRE_DEL_HOST]
  - Usuario:               [NOMBRE_DEL_USUARIO]
==========================================================