-- models/cities_dbt.sql
{{
    config(
        materialized='table',
        schema='examples',
        schema_prefix=true
    )
}}

SELECT *
FROM {{ source('examples', 'hw25000') }}
