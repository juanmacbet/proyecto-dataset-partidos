# Proyecto Creación Dataset de partidos de la Liga Española 

## Descripción  
Este es un proyecto que tiene como objetivo la creación de un Dataset donde se refleje información de los partidos jugados
en la Primera División de la Liga Española entre las temporadas 2010/2011 y 2022/2023.

---

## Estructura del Repositorio  
- data/ → contiene el Dataset ya procesado, la información necesaria para entender el dataset y algunos puntos a tener en cuenta antes de utilizarlo
- notebooks/ → 

    - carpeta 'csv/' con los csv de donde extraeremos los datos originales

    - carpeta 'scripts_python/' con los scripts .py necesarios para tratar el Dataset

    - carpeta 'scripts_sql/' con los scripts .sql necesarios para tratar el Dataset

    - archivo 'instrucciones.md' con las instrucciones para crear el Dataset

- images → imagen del Dataset
- requirements.txt → librerías necesarias para ejecutar el proyecto
- README.md → documentación principal
- LICENSE → licencia

---

## Instalación y Uso  
1. Clonar este repositorio:
   
    *git clone https://github.com/juanmacbet/proyecto-creacion-dataset-partidos.git*
3. Entrar en la carpeta del proyecto
4. Instalar las dependencias:
   
    *pip install -r requirements.txt*
5. Seguir las instrucciones que hay en el archivo 'instrucciones.md' ubicado en la carpeta 'notebooks/' 

---

## Resultados
Como resultado se obtiene un Dataset con 4904 partidos listo para ser exportado y usado en el entrenamiento de algún modelo de ML como podría ser un modelo de predicción de resultados de partidos

#### Limitaciones del análisis:
Este Dataset contiene algunas limitaciones como pueden ser algunos datos faltantes que fueron rellenados para no dejarlos como valores nulos, estos datos rellenados han sido correctamente marcados para facilitar al usuario su identicación y prevenir posibles errores inesperados

---

### Visualizaciones
#### Dataset en la DB:  

![Dataset en DB](images/dataset.png)

---

## Tecnologías Utilizadas

- **Python** → Lenguaje principal para la conexión y manipulación de la base de datos.
- **Visual Studio Code** → Entorno usado para desarrollar y ejecutar los scripts de Python.
- **MySQL Workbench** → Herramienta usada para crear y administrar la base de datos SQL local.
- **MySQL (SQL)** → Lenguaje usado para crear, editar y consultar la base de datos.
- **Pandas** → Manipulación y análisis de datos obtenidos de la base de datos.
- **Git & GitHub** → Control de versiones y publicación del proyecto.

---

## Autor  

- **Juan Manuel Cano Betancourt**
- [GitHub](https://github.com/juanmacbet)
- [LinkedIn](https://www.linkedin.com/in/juan-manuel-cano-betancourt-1887401b7/)
- [Email](mailto:juanmacanobetancourt@gmail.com)

---

## Licencia

Este proyecto está bajo la licencia [MIT](./LICENSE).
