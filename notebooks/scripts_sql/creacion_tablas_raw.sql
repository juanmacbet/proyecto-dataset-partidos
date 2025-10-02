USE db_laliga;

CREATE TABLE IF NOT EXISTS raw_matches (
  competition       VARCHAR(100),
  `date`           DATE,
  local_team        VARCHAR(150),
  local_coach       VARCHAR(150),
  local_formation   VARCHAR(50),
  local_goals       INT,
  local_team_id     INT,
  away_team         VARCHAR(150),
  away_formation    VARCHAR(50),
  away_goals        INT,
  away_team_id      INT,
  away_coach        VARCHAR(150),
  season            VARCHAR(30),
  round             INT
);

CREATE TABLE IF NOT EXISTS raw_standings (
  final_position INT,
  team VARCHAR(150),
  week_1 INT, week_2 INT, week_3 INT, week_4 INT, week_5 INT, week_6 INT,
  week_7 INT, week_8 INT, week_9 INT, week_10 INT, week_11 INT, week_12 INT,
  week_13 INT, week_14 INT, week_15 INT, week_16 INT, week_17 INT, week_18 INT,
  week_19 INT, week_20 INT, week_21 INT, week_22 INT, week_23 INT, week_24 INT,
  week_25 INT, week_26 INT, week_27 INT, week_28 INT, week_29 INT, week_30 INT,
  week_31 INT, week_32 INT, week_33 INT, week_34 INT, week_35 INT, week_36 INT,
  week_37 INT, week_38 INT,
  season VARCHAR(30)
);