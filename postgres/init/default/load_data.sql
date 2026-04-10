-- Copy data from CSV into the final table
COPY public.cities(latd, latm, lats, ns, lond, lonm, lons, ew, city, state)
FROM '/docker-entrypoint-initdb.d/data/cities.csv'
DELIMITER ','
CSV HEADER;

-- Copy data from CSV into the final table
COPY public.hw25000(id, height, weight)
FROM '/docker-entrypoint-initdb.d/data/hw25000.csv'
DELIMITER ','
CSV HEADER;

-- Copy data from CSV into the final table
COPY public.cat_facts(fact)
FROM '/docker-entrypoint-initdb.d/data/catfact.csv'
DELIMITER ','
CSV HEADER;
