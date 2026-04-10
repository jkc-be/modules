-- macros/create_mirror_table.sql
{% macro create_mirror_table_if_not_exists() %}
{% set create_table_query %}
        CREATE TABLE IF NOT EXISTS {{ this }} (
            ticker TEXT NOT NULL,
            timestamp TIMESTAMP NOT NULL,
            open NUMERIC,
            high NUMERIC,
            low NUMERIC,
            close NUMERIC,
            volume NUMERIC,
            vwap NUMERIC,
            transactions INTEGER,
            source_soft_deleted BOOLEAN DEFAULT FALSE,
            source_soft_deleted_datetime TIMESTAMP,
            source_created_datetime TIMESTAMP DEFAULT current_timestamp,
            meta_created_datetime TIMESTAMP DEFAULT current_timestamp,
            meta_updated_datetime TIMESTAMP DEFAULT current_timestamp,
            meta_operation TEXT,
            meta_job_id TEXT,
            PRIMARY KEY (ticker, timestamp)
        );
    {% endset %}
{% do run_query(create_table_query) %}
{% endmacro %}
