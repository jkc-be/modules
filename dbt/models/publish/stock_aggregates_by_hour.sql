-- models/publish/stock_aggregates_by_hour.sql
{{
    config(
        materialized='table',
        schema='publish',
        prefix=false
    )
}}

WITH
    hourly_groups AS (
        SELECT
            ticker
            , DATE_TRUNC('hour', timestamp) AS hour_utc
            , MIN(timestamp) AS period_start_utc
            , MAX(timestamp) AS period_end_utc
        FROM {{ ref('stock_aggregates_mirror') }}
        GROUP BY ticker, DATE_TRUNC('hour', timestamp)
    )

    , hourly_data AS (
        SELECT
            d.*
            , FIRST_VALUE(m.open) OVER (
                PARTITION BY d.ticker, d.hour_utc
                ORDER BY m.timestamp
            ) AS open
            , MAX(m.high) OVER (PARTITION BY d.ticker, d.hour_utc) AS high
            , MIN(m.low) OVER (PARTITION BY d.ticker, d.hour_utc) AS low
            , SUM(m.volume) OVER (PARTITION BY d.ticker, d.hour_utc) AS volume
            , ROUND(AVG(m.vwap) OVER (PARTITION BY d.ticker, d.hour_utc)::NUMERIC, 4) AS vwap
            , COUNT(*) OVER (PARTITION BY d.ticker, d.hour_utc) AS trade_count
        FROM hourly_groups AS d
            INNER JOIN {{ ref('stock_aggregates_mirror') }} AS m
                ON
                    d.ticker = m.ticker
                    AND DATE_TRUNC('hour', m.timestamp) = d.hour_utc
    )

SELECT DISTINCT
    ticker
    , hour_utc AS timestamp_utc
    , period_start_utc
    , period_end_utc
    , period_start_utc AT TIME ZONE 'Europe/Brussels' AS period_start_cest
    , period_end_utc AT TIME ZONE 'Europe/Brussels' AS period_end_cest
    , ROUND(open::NUMERIC, 4) AS open
    , ROUND(high::NUMERIC, 4) AS high
    , ROUND(low::NUMERIC, 4) AS low
    , volume
    , vwap
    , trade_count
FROM hourly_data
