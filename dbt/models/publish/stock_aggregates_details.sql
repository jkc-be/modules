-- models/publish/stock_aggregates_details.sql
{{
    config(
        materialized='table',
        schema='publish',
        prefix=false
    )
}}

SELECT
    ticker
    , timestamp AS timestamp_utc
    , timestamp AT TIME ZONE 'UTC' AT TIME ZONE 'Europe/Brussels' AS timestamp_cest
    , open
    , high
    , low
    , close
    , volume
    , (close - open) AS price_change
    , ((close - open) / open * 100.0) AS price_change_percent
FROM {{ ref('stock_aggregates_mirror') }}
