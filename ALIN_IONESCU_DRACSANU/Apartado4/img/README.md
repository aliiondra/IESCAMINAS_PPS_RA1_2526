# Apartado 4: Smart Contract Solidity y Merkle Trees (2.5 Puntos)

## 1. Smart Contract: `MerkleVerifier.sol`

El contrato `MerkleVerifier.sol` actúa como "Root of Trust" de una cadena de datos privada. Su función es verificar criptográficamente que un dato individual pertenece a un conjunto más grande sin tener que exponer o almacenar todos los datos en la *blockchain*.

Un Merkle Tree es una estructura de datos que utiliza el *hashing* para asegurar la integridad y la pertenencia.

* **`merkleRoot` (raíz):** Es el *hash* final que resume todos los datos. Si un solo bit de información cambia en el conjunto original, la `merkleRoot` es completamente diferente. Este *hash* se almacena inmutablemente en el contrato.
* **`proof` (prueba):** Es el camino criptográfico que permite reconstruir la `merkleRoot` desde un dato individual.

La función `verify` es el corazón del contrato y recibe dos parámetros esenciales: el *hash* del dato a probar (`leaf`) y el camino criptográfico (`proof`).

La lógica interna es un bucle que:
1.  Comienza con el **`leaf`** como el *hash* actual.
2.  Itera a través del **`proof`**, combinando el *hash* actual con el *hash* del vecino para subir un nivel en el árbol.
3.  Aplica la **regla de orden canónico** (`if (computedHash < proofElement)`) para asegurar que los *hashes* siempre se concatenen de forma consistente.
4.  Si el *hash* resultante es igual a la **`merkleRoot`** almacenada, devuelve `true`.

Este mecanismo garantiza la trazabilidad y la integridad de los datos asociados a la raíz.