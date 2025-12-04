#!/bin/bash

# 1. La MAC del equipo en el que se lanza.
MAC=$(ip a | grep -oE '([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}' | head -n 1)

# 2. El sistema operativo concreto en el que se ejecuta el script.
OS=$(cat /etc/os-release | grep PRETTY_NAME | cut -d '=' -f 2 | tr -d '"')

# 3. El nombre del equipo desde el que se lanza y el usuario que ha lanzado el script.
HOSTNAME=$(hostname)
USUARIO=$(whoami)

# Mostrar todos los datos en un mensaje único
echo "=========================================================="
echo "  - MAC del Equipo:        $MAC"
echo "  - Sistema Operativo:     $OS"
echo "  - Nombre del Host:       $HOSTNAME"
echo "  - Usuario Ejecutor:      $USUARIO"
echo "=========================================================="