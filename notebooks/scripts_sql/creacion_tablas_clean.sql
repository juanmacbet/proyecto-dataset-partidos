USE db_laliga;

CREATE TABLE IF NOT EXISTS teams (
    team_id INT AUTO_INCREMENT PRIMARY KEY,
    team_name VARCHAR(150) NOT NULL
);

CREATE TABLE IF NOT EXISTS clean_standings (
    team_id INT NOT NULL,
    season VARCHAR(20) NOT NULL,
    round INT NOT NULL,
    points INT NOT NULL,
    PRIMARY KEY (team_id, season, round)
);

CREATE TABLE IF NOT EXISTS clean_positions (
    team_id INT NOT NULL,
    season VARCHAR(20) NOT NULL,
    round INT NOT NULL,
    position INT NOT NULL,
    PRIMARY KEY (team_id, season, round)
);

CREATE TABLE IF NOT EXISTS clean_matches (
    match_id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    season VARCHAR(20),
    round INT,
    local_team VARCHAR(150),
    away_team VARCHAR(150),
    local_coach VARCHAR(150),
    away_coach VARCHAR(150),
    local_formation VARCHAR(50),
    away_formation VARCHAR(50),
    local_goals INT,
    away_goals INT,
    local_team_id INT NOT NULL,
    away_team_id INT NOT NULL,
    local_coach_id INT NULL,
    away_coach_id INT NULL,
    local_formation_id INT NULL,
    away_formation_id INT NULL,
    local_prev_position INT NULL,
    away_prev_position INT NULL,
    match_date DATE,
    result CHAR(1) NULL CHECK (result IN ('1','X','2'))
);

CREATE TABLE IF NOT EXISTS coaches (
    coach_id INT AUTO_INCREMENT PRIMARY KEY,
    coach_name VARCHAR(150) NOT NULL
);

CREATE TABLE IF NOT EXISTS formations (
    formation_id INT AUTO_INCREMENT PRIMARY KEY,
    formation_name VARCHAR(50) NOT NULL
);



