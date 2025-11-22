INSERT INTO weather (name, region, country, lat, long, timezone, temp_c, temp_f, 
    condition, condition_icon, wind_kph, pressure_in, precipitation_in, humidity, 
    cloud, last_updated_epoch) 
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);