from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Optional

# Los modelos Pydantic definen la estructura y validan los datos de entrada/salida

# modelo base para la creación de una tarea (solo necesita el título)
# se usa en la petición POST
class TareaBase(BaseModel):
    # Field(...) indica que este campo es obligatorio
    titulo: str = Field(..., example="Completar la documentación de la API")

# Modelo de la tarea completa (incluye ID y estado)
# Se usa en las respuestas GET, POST y PUT
class Tarea(TareaBase):
    id: int = Field(..., example=1)
    hecha: bool = Field(False, example=False)
    
    # Configuración para que Pydantic funcione con la lista 'tareas' (simulación de DB)
    model_config = {
        "from_attributes": True
    }


# Modelo para actualizar una tarea
# todos los campos son Optional (opcionales) porque solo enviaremos el que queremos cambiar
class TareaUpdate(BaseModel):
    titulo: Optional[str] = Field(None, example="Refactorizar el código")
    hecha: Optional[bool] = Field(None, example=True)


# 2- simulación de la Base de Datos (Lista de Tareas)
# esta lista actúa como nuestra base de datos volátil (se borra al reiniciar el servidor)

tareas: List[dict] = [
    {"id": 1, "titulo": "Hacer tarea de matemáticas", "hecha": False},
    {"id": 2, "titulo": "Estudiar para el examen", "hecha": True}
]
# variable para generar el siguiente ID automáticamente
next_id: int = 3


# 3- inicia  la Aplicación 
app = FastAPI(
    title="API de Tareas",
    description="Una API REST simple para gestionar una lista de tareas (CRUD)."
)


# implementación de los Endpoints CRUD

@app.get("/", summary="Ruta de Bienvenida")
def inicio():
    """Ruta de bienvenida inicial."""
    # resultado Esperado: Status 200 OK
    #  cuerpo de Respuesta: {"mensaje": "Bienvenido a mi API REST de Tareas. Usa /tasks para empezar."}
    return {"mensaje": "Bienvenido a mi API REST de Tareas. Usa /tasks para empezar."}

# 1. GET – Obtener todas las tareas
@app.get(
    "/tasks", 
    response_model=List[Tarea], 
    summary="Obtener todas las tareas"
)
def obtener_todas_tareas():
    """
    Devuelve la lista completa de tareas.
    """
    # Resultado Esperado: Status 200 OK
    # Cuerpo de Respuesta: [{"id": 1, "titulo": "...", "hecha": false}, {"id": 2, "titulo": "...", "hecha": true}]
    return tareas

# 2. GET – Obtener una tarea específica por ID
@app.get(
    "/tasks/{tarea_id}", 
    response_model=Tarea, 
    summary="Obtener una tarea por ID"
)
def obtener_tarea_por_id(tarea_id: int):
    """
    Devuelve una tarea específica usando su ID.
    """
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            # Resultado Esperado (Éxito): Status 200 OK
            # Cuerpo de Respuesta: {"id": 1, "titulo": "Hacer tarea de matemáticas", "hecha": false}
            return tarea
    
    # Si la tarea no se encuentra, lanzamos una excepción 404 Not Found
    # Resultado Esperado (Error): Status 404 Not Found
    # Cuerpo de Respuesta: {"detail": "Tarea con ID {id} no encontrada"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail=f"Tarea con ID {tarea_id} no encontrada"
    )

# 3. POST – Agregar una nueva tarea
@app.post(
    "/tasks", 
    response_model=Tarea, 
    status_code=status.HTTP_201_CREATED, # Indicamos que se ha creado un recurso
    summary="Crear una nueva tarea"
)
def crear_tarea(tarea_data: TareaBase):
    """
    Crea una nueva tarea a partir del título proporcionado. 
    Se asigna un ID automáticamente y el estado 'hecha' es False.
    """
    global next_id
    
    nueva_tarea = {
        "id": next_id,
        "titulo": tarea_data.titulo,
        "hecha": False
    }
    
    tareas.append(nueva_tarea)
    next_id += 1
    
    # Resultado Esperado: Status 201 Created
    # Cuerpo de Respuesta: {"id": 3, "titulo": "Comprar el pan", "hecha": false}
    return nueva_tarea

# 4. PUT – Editar una tarea existente
@app.put(
    "/tasks/{tarea_id}", 
    response_model=Tarea, 
    summary="Actualizar una tarea"
)
def actualizar_tarea(tarea_id: int, tarea_update: TareaUpdate):
    """
    Actualiza el título y/o el estado 'hecha' de una tarea existente.
    """
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            # Actualiza el título si se proporciona (no es None)
            if tarea_update.titulo is not None:
                tarea["titulo"] = tarea_update.titulo
            
            # Actualiza el estado 'hecha' si se proporciona
            if tarea_update.hecha is not None:
                tarea["hecha"] = tarea_update.hecha
            
            # Resultado Esperado (Éxito): Status 200 OK
            # Cuerpo de Respuesta: {"id": 1, "titulo": "Tarea Actualizada", "hecha": true}
            return tarea
            
    # Si la tarea no se encuentra
    # Resultado Esperado (Error): Status 404 Not Found
    # Cuerpo de Respuesta: {"detail": "Tarea con ID {id} no encontrada"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail=f"Tarea con ID {tarea_id} no encontrada"
    )

# 5. DELETE – Eliminar una tarea
@app.delete(
    "/tasks/{tarea_id}", 
    status_code=status.HTTP_204_NO_CONTENT, # Este código es estándar para DELETE exitoso sin contenido de retorno
    summary="Eliminar una tarea"
)
def eliminar_tarea(tarea_id: int):
    """
    Elimina una tarea de la lista.
    Devuelve un código 204 (No Content) si es exitoso.
    """
    global tareas
    
    # Almacenamos la longitud de la lista antes del filtrado
    tareas_antes = len(tareas)
    # Creamos una nueva lista excluyendo la tarea con el ID proporcionado
    tareas = [tarea for tarea in tareas if tarea["id"] != tarea_id]
    tareas_despues = len(tareas)
    
    if tareas_antes == tareas_despues:
        # Si las longitudes son iguales, la tarea no se encontró
        # Resultado Esperado (Error): Status 404 Not Found
        # Cuerpo de Respuesta: {"detail": "Tarea con ID {id} no encontrada"}
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Tarea con ID {tarea_id} no encontrada"
        )
    
    # Resultado Esperado (Éxito): Status 204 No Content (No hay cuerpo de respuesta)
    return