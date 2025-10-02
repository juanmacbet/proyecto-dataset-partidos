# Carpeta data

Tenemos 4 archivos .csv, el archivo principal es el 'dataset_matches_2010_2023_ligaesp.csv', los otros son referencias pero igualmente importantes. 

Este Dataset incluye los datos de casi la totalidad de los partidos de fútbol disputados en la Primera División Española entre la temporada 2010/2011 y la 2022/2023… 

Las columnas con las que cuenta el archivo principal del Dataset son las siguientes:

- match_id: el ID del partido
- season: la temporada (en formato XXXX/XXXX)
- round: la jornada de la liga correspondiente
- local_team_id: el ID del equipo local
- away_team_id: el ID del equipo visitante
- local_coach_id: el ID del entrenador local
- away_coach_id: el ID del entrenador visitante
- local_formation_id: el ID de la formación inicial local
- away_formation_id: el ID de la formación inicial visitante
- falta_prev_pos: columna bandera o interruptor que si se encuentra en ‘1’, indica al usuario que debe tener cuidado con los valores de las columnas ‘local_prev_position’, ‘away_prev_position’ y ‘diff_prev_position’, ya que corresponden a partidos que se jugaron la primera jornada de una temporada, por lo tanto carecen de jornada previa, y por ende no hay un valor verídico que ocupe estas columnas, así que el valor que aparece es ‘0’
- local_prev_position: la posición en la liga que ocupaba el equipo local antes de que se disputara esta jornada
- away_prev_position: la posición en la liga que ocupaba el equipo visitante antes de que se disputara esta jornada
- diff_prev_position: número de posiciones de diferencia que había entre el equipo local y el visitante antes de que se disputara esta jornada
- falta_last_pos: parecida a la columna ‘falta_prev_pos’, pero en este caso al estar el valor en 1 lo que indica al usuario es que las columnas ‘local_last_season_position’ y ‘away_last_season_position’ no son verídicas, ya que faltaban datos y para que no quedarán como valores nulos se han rellenado en este caso con ‘0’
- local_last_season_position: la posición en la que acabó el equipo local la temporada pasada en la liga (el valor - 3 indica que es un equipo recién ascendido que se encontraba en segunda división la temporada pasada)
- away_last_season_position: la posición en la que acabó el equipo visitante la temporada pasada en la liga (el valor - 3 indica que es un equipo recién ascendido que se encontraba en segunda división la temporada pasada)
- h2h_wins_local: para cada enfrentamiento indica el registro que se tenía hasta el momento de las veces que partido había acabado en victoria para el equipo local.
- h2h_wins_away: lo mismo pero acabando en empate
- h2h_draws: lo mismo pero acabando en victoria del equipo visitante
- result: resultado del partido (‘1’=Victoria Local, ‘X’= Empate, ‘2’=Victoria Visitante)

Los IDs con su nombres de equipo, entrenador, etc, correspondiente se encuentran en las tablas de referencia (coaches, formations y teams).
