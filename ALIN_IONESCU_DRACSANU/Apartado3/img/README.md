#  Apartado 3: Control de versiones con Git y branching (2.5 Puntos)

Git es un sistema de control de versiones para registrar, organizar y gestionar los cambios de un proyecto, facilitando la colaboración. En este tutorial de Git aprendemos de una forma práctica y visual cómo se crean y gestionan commits, cómo trabajar con ramas y cómo se integran los cambios entre sí. A través de ejercicios interactivos, aprendemos a controlar y mantener un proyecto de Git de manera efectiva y segura.

---

## 1. Main: Gestión local

Esta sección se enfoca en los fundamentos de Git y en las técnicas avanzadas para manipular y limpiar el historial de commits en el entorno local.

| Capítulo | Enfoque y objetivos | Conceptos clave |
| :--- | :--- | :--- |
| **Capítulo 1: Fundamentos** | Desarrolla ejercicios sobre ramas y la integración de cambios. | **`git commit`**, `git branch`, `git checkout`, `git merge`, **`git rebase`**. |
| **Capítulo 2: Deshacer Cambios** | Enseña a usar referencias para deshacer cambios y moverse por los *commits* o revertirlos. | **`git checkout <commit>`**, referencias (`^`, `~`), **`git reset`** y **`git revert`**. |
| **Capítulo 3: Rebase Interactivo** | Introduce el concepto de aplicar commits específicos en otra rama y hacer un rebase interactivo para reordenar, eliminar o modificar *commits*. | **`git cherry-pick`** y **`git rebase -i`**. |
| **Capítulo 4: Manipulación Avanzada** | Profundiza en la manipulación de commits y versiones. | **`git commit --amend`** y **`git tag`**. |
| **Capítulo 5: Técnicas Avanzadas** | Aborda técnicas avanzadas para gestionar el historial: *rebase* complejos, *cherry-pick* para organizar *commits* entre ramas. | Mantiene un historial limpio y controlado incluso en proyectos con muchas ramas. |

---

## 2. Remote: colaboración y repositorios

Este capítulo nos enseña a trabajar con repositorios remotos, cómo sincronizar cambios con el servidor y mantener un historial seguro y organizado en un entorno de colaboración.

* **Clonación y ramas remotas:** Aprendemos a clonar repositorios y a movernos por ramas remotas y locales.
    * Conceptos Importantes: **`git clone`**, **`git checkout o/main`**.
* **Sincronización:** Nos enseña a traer cambios a local y a subir cambios a remoto.
    * Conceptos Importantes: **`git fetch`**, **`git pull`**, **`git push`**.
* **Colaboración segura:** Introduce el concepto de `fakeTeamwork` y el uso de la opción **`--rebase`** con `pull` para mantener un historial limpio y lineal.