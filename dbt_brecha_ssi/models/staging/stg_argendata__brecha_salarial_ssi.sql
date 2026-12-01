-- Bronze | Source: ArgenData file 16 (gender pay gap, SSI vs economy, 1996-2022)
-- Grain: one row per year x sector

with source as (

    select * from {{ ref('raw_brecha_salarial_ssi') }}

),

renamed as (

    select
        cast(trim(periodo) as integer)    as year,
        {{ normalize_sector('sector') }}  as sector_code,
        trim(sector)                      as sector_label_raw,
        {{ to_double('brecha') }}         as gender_pay_gap
    from source

)

select * from renamed
