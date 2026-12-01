-- Bronze | Source: ArgenData file 14 (female share of employment, knowledge-based services vs total economy, 2007-2023)
-- Grain: one row per year x sector

with source as (

    select * from {{ ref('raw_participacion_femenina_sbc') }}

),

renamed as (

    select
        cast(trim(anio) as integer)       as year,
        {{ normalize_sector('sector') }}  as sector_code,
        trim(sector)                      as sector_label_raw,
        {{ to_double('prop_mujeres') }}   as female_share
    from source

)

select * from renamed
