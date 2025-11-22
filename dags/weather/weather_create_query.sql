CREATE TABLE IF NOT EXISTS weather (
            name VARCHAR NOT NULL,
            region VARCHAR,
            country VARCHAR,
            lat DECIMAL(9, 6),
            long DECIMAL(9, 6),
            timezone VARCHAR,
            temp_c DECIMAL(5, 2),
            temp_f DECIMAL(5, 2),
            condition VARCHAR,
            condition_icon VARCHAR,
            wind_kph DECIMAL(5, 2),
            pressure_in DECIMAL(5, 2),
            precipitation_in DECIMAL(5, 2),
            humidity DECIMAL(5, 2),
            cloud DECIMAL(5, 2),
            last_updated_epoch BIGINT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

