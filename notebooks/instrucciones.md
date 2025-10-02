# Instrucciones para crear el Dataset

Lo primero, vamos a necesitar tener a mano MySQL Workbench, un entorno para ejecutar los scripts Python, por ejemplo VisualStudioCode, y un servidor SQL al cual tengamos acceso con una Base de Datos creada llamada 'db_laliga';

Para no liarnos vamos a considerar que la carpeta 'notebooks/' es la "carpeta raíz"..

Partimos de que tenemos 2 CSVs en la carpeta ‘csv/’ llamados ‘Matches.csv’ y ‘Standings.csv’.

Lo primero que hay que hacer es crear un archivo ‘.env’ en la misma carpeta donde se encuentran los scripts de python, en este caso en la carpeta ‘scripts_python’, con las siguientes variables correspondientes a nuestra base de datos sql:

- DB_HOST: host de la db
- DB_USER: usuario de la db
- DB_PASSWORD: contraseña de la db
- DB_NAME: nombre de la db
- DB_PORT: puerto de la db (opcional, si no se especifica usará por defecto el 3306)

Tras ello, tenemos que seguir el siguiente orden de ejecución de los scripts:

(Los .sql se ejecutan desde el Workbench estando dentro de la base de datos)

1. creacion_tablas_raw.sql: crea las dos tablas raw donde se van a insertar los datos de los dos CSVs respectivamente

2. extraccion.py: accede a los CSVs, corrige algunos nombres de columnas, e inserta los datos en las tablas que creamos antes

3. creacion_tablas_clean.sql: crea las tablas de IDs, además de las tablas finales

4. asignar_ids_equipos.py: saca todos los equipos de primera de la tabla ‘matches_raw’ y los añade a la tabla de ‘teams’ asignándoles un ID

5. insertar_en_clean_matches.py: coge los partidos de primera de la tabla ‘matches_raw’, mapea sus equipos con sus respectivos IDs de la tabla ‘teams’, cambia el formato de la columna ‘season’ y finalmente inserta los datos en la tabla ‘matches_clean’

6. insertar_en_clean_standings.py: normaliza los nombres de los equipos, cambia el formato de la tabla de horizontal a vertical para que sea más fácil de ampliar en un futuro, asigna a cada equipo su ID y por último inserta los datos en la tabla ‘clean_standings’

7. insertar_en_clean_positions.py: convierte la datos de la tabla ‘clean_standings’ en una nueva tabla donde en lugar de los puntos se muestra la posición, esta nueva tabla es la ‘clean_positions’

8. actualizar_clean_matches.py: extrae los entrenadores y formaciones de los partidos de la tabla ‘clean_matches’ y los añade a sus respectivas tablas asignándoles IDs, calcula el valor de la columna ‘result’ en función del número de goles de cada equipo y asigna las posiciones previas de cada equipo por cada partido desde la tabla ‘clean_positions’

9. añadir_features.sql: crea por seguridad una copia de la tabla ‘clean_matches’ llamada ‘clean_matches_features’ donde se realizarán algunos cambios de estructura

10. nuevas_features.py: ya en la tabla ‘clean_matches_features’, limpia los valores faltantes de las columnas ‘x_prev_position’, además de añadir dos nuevas columnas que indican la posición en la que acabó cada equipo la anterior temporada

11. nuevas_features_2.py: añade unas nuevas columnas de registro de resultados donde se puede ver el historial de empates, victorias y derrotas de cada enfrentamiento

12. nuevas_features_3.py: añade un indicador de que partidos tenían determinadas columnas faltantes para tenerlo en cuenta a la hora de preprocesar y entrenar un modelo con este dataset

Finalmente solo tenemos que exportar las tablas útiles ‘clean_matches_features’ (seleccionando solo las columnas estrictamente necesarias o bien seleccionando las columnas que veamos convenientes), ‘teams’, ‘formations’ y ‘coaches’.
