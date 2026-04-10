-- models/mirror/stock_aggregates_mirror.sql
{%- set source_table = source('staging', 'stock_aggregates_staging') -%}

{{
    config(
        materialized='incremental',
        unique_key=['ticker', 'timestamp'],
        schema='mirror'
    )
}}

SELECT
    src.ticker
    , (TO_TIMESTAMP(src.timestamp::BIGINT / 1000) AT TIME ZONE 'UTC') AS timestamp
    , src.open
    , src.high
    , src.low
    , src.close
    , src.volume
    , src.vwap
    , src.transactions
    , src.source_created_datetime
    , CURRENT_TIMESTAMP AS meta_loaded_datetime
FROM {{ source_table }} AS src
WHERE
    NOT src.source_soft_deleted
{% if is_incremental() %}
AND NOT EXISTS (
    SELECT 1 FROM {{ this }} AS mirror
    WHERE
        mirror.ticker = src.ticker
        AND mirror.timestamp = (TO_TIMESTAMP(src.timestamp::BIGINT / 1000) AT TIME ZONE 'UTC')
)
{% endif %}
