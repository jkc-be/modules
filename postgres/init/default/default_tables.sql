-- default_tables.sql
CREATE TABLE IF NOT EXISTS public.cities (
    latd INTEGER
    , latm INTEGER
    , lats INTEGER
    , ns TEXT
    , lond INTEGER
    , lonm INTEGER
    , lons INTEGER
    , ew TEXT
    , city TEXT
    , state TEXT
    , created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS public.hw25000 (
    id INTEGER
    , height FLOAT
    , weight FLOAT
    , created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS public.cat_facts (
    fact TEXT
    , created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
