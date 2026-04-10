-- macros/mark_staged_records.sql
{% macro mark_staged_records() %}
    update {{ source('staging', 'stock_aggregates_staging') }}
    set
        source_soft_deleted = 't'::boolean,
        source_soft_deleted_datetime = current_timestamp
    from {{ ref('stock_aggregates_mirror') }} mirror
    where {{ source('staging', 'stock_aggregates_staging') }}.ticker = mirror.ticker
    and (to_timestamp({{ source('staging', 'stock_aggregates_staging') }}.timestamp::bigint/1000) at time zone 'UTC') = mirror.timestamp
{% endmacro %}
