-- Bronze | Source: ArgenData file 15 (female share of registered employment, SSI vs economy, 1996-2022)
-- Grain: one row per year x sector

with source as (

    select * from {{ ref('raw_participacion_femenina_ssi') }}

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
