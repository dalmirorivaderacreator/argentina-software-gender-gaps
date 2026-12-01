-- Bronze | Source: hand-maintained sector catalog seed (conformed sector dimension)
-- Grain: one row per sector_code

with source as (

    select * from {{ ref('seed_sector_catalog') }}

),

renamed as (

    select
        upper(trim(sector_code))  as sector_code,
        trim(sector_name_es)      as sector_name_es,
        trim(sector_name_en)      as sector_name_en,
        lower(trim(sector_role))  as sector_role,
        trim(source_label)        as source_label
    from source

)

select * from renamed
