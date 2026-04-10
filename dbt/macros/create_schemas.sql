-- macros/create_schemas.sql
{% macro create_schemas() %}
{% if execute %}
    {% set create_staging_schema %}
      CREATE SCHEMA IF NOT EXISTS private_staging;
    {% endset %}
    {% set create_mirror_schema %}
      CREATE SCHEMA IF NOT EXISTS private_mirror;
    {% endset %}

    {% do run_query(create_staging_schema) %}
    {% do run_query(create_mirror_schema) %}

  {% endif %}

{% endmacro %}
