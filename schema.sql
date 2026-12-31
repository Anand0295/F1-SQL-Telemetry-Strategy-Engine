CREATE TABLE IF NOT EXISTS race_laps (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    race TEXT NOT NULL,
    driver TEXT NOT NULL,
    lap INTEGER NOT NULL,
    lap_time REAL,
    compound TEXT,
    stint INTEGER,
    s1 REAL,
    s2 REAL,
    s3 REAL,
    life INTEGER,
    pos INTEGER,
    status INTEGER,
    pb INTEGER
);

CREATE INDEX IF NOT EXISTS idx_race_driver ON race_laps (race, driver);
CREATE INDEX IF NOT EXISTS idx_compound_life ON race_laps (compound, life);
