# API REST de Gestión de Tareas (API_android)

Este proyecto consiste en el desarrollo de una API RESTful construida con Python y FastAPI, diseñada para gestionar una lista de tareas (To-Do list) mediante operaciones CRUD completas. El repositorio se llama `API_android` y centraliza su lógica en el archivo `main.py`[cite: 9].

**Autor:** Roberto Daniel Ramos Flores

## Características Principales

*   **Operaciones CRUD:** Implementa todos los métodos HTTP estándar para interactuar con los recursos:
    *   **GET:** Obtener la lista completa de tareas o una específica por su ID.
    *   **POST:** Crear nuevas tareas con validación automática de campos requeridos.
    *   **PUT:** Actualizar parcialmente una tarea existente (título o estado).
    *   **DELETE:** Eliminar una tarea (retornando un código 204 No Content en caso de éxito).
*   **Validación de Datos:** Utiliza modelos de **Pydantic** (`TareaBase`, `Tarea`, `TareaUpdate`) para definir la estructura, tipado estricto y validación automática de los datos de entrada y salida[cite: 9].
*   **Almacenamiento en Memoria:** Simula una base de datos utilizando una lista nativa de Python (`tareas: List[dict]`) que actúa como almacenamiento volátil durante la ejecución del servidor[cite: 9].
*   **Manejo de Excepciones:** Incorpora el uso de `HTTPException` para devolver códigos de estado `404 Not Found` cuando el usuario intenta buscar, actualizar o eliminar un ID inexistente[cite: 9].
*   **Documentación Automática:** Al utilizar FastAPI, la API genera automáticamente interfaces interactivas de documentación (Swagger UI y ReDoc).

## Tecnologías Utilizadas

*   **Lenguaje:** Python[cite: 9]
*   **Framework:** FastAPI[cite: 9]
*   **Validación de Modelos:** Pydantic[cite: 9]
*   **Entorno de Desarrollo:** Visual Studio Code

## Estructura del Proyecto

El repositorio cuenta con una estructura minimalista enfocada en el backend[cite: 9]:

*   `main.py`: Archivo principal que inicializa la aplicación FastAPI, define los modelos de datos y contiene la lógica de todos los endpoints (rutas) de la API[cite: 9].
*   `.gitignore`: Archivo para excluir directorios y archivos temporales del control de versiones (como entornos virtuales)[cite: 9].
