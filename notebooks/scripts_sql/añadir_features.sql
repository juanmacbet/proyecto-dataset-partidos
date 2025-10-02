USE db_laliga;

CREATE TABLE IF NOT EXISTS clean_matches_features AS
SELECT * FROM clean_matches;

ALTER TABLE clean_matches_features
ADD COLUMN diff_prev_position INT,
ADD COLUMN local_last_season_position INT,
ADD COLUMN away_last_season_position INT,
ADD COLUMN h2h_wins_local INT DEFAULT 0,
ADD COLUMN h2h_wins_away INT DEFAULT 0,
ADD COLUMN h2h_draws INT DEFAULT 0,
ADD COLUMN falta_prev_pos TINYINT DEFAULT 0,
ADD COLUMN falta_last_pos TINYINT DEFAULT 0;

