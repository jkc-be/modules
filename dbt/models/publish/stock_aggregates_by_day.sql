-- models/publish/stock_aggregates_by_day.sql
{{
    config(
        materialized='table',
        schema='publish',
        prefix=false
    )
}}

WITH
    daily_groups AS (
        SELECT
            ticker
            , DATE_TRUNC('day', timestamp) AS day_utc
            , MIN(timestamp) AS period_start_utc
            , MAX(timestamp) AS period_end_utc
        FROM {{ ref('stock_aggregates_mirror') }}
        GROUP BY ticker, DATE_TRUNC('day', timestamp)
    )

    , daily_data AS (
        SELECT
            d.*
            , MAX(m.high) OVER (PARTITION BY d.ticker, d.day_utc) AS high
            , MIN(m.low) OVER (PARTITION BY d.ticker, d.day_utc) AS low
            , SUM(m.volume) OVER (PARTITION BY d.ticker, d.day_utc) AS volume
            , ROUND(AVG(m.vwap) OVER (PARTITION BY d.ticker, d.day_utc)::NUMERIC, 4) AS vwap
            , COUNT(*) OVER (PARTITION BY d.ticker, d.day_utc) AS trade_count
        FROM daily_groups AS d
            INNER JOIN {{ ref('stock_aggregates_mirror') }} AS m
                ON
                    d.ticker = m.ticker
                    AND DATE_TRUNC('day', m.timestamp) = d.day_utc
    )

SELECT DISTINCT
    ticker
    , day_utc AS timestamp_utc
    , period_start_utc
    , period_end_utc
    , period_start_utc AT TIME ZONE 'Europe/Brussels' AS period_start_cest
    , period_end_utc AT TIME ZONE 'Europe/Brussels' AS period_end_cest
    , ROUND(high::NUMERIC, 4) AS high
    , ROUND(low::NUMERIC, 4) AS low
    , volume
    , vwap
    , trade_count
    , ROUND((high - low)::NUMERIC, 4) AS price_change
    , ROUND(((high - low) / NULLIF(vwap, 0) * 100.0)::NUMERIC, 4) AS price_change_percent
FROM daily_data
