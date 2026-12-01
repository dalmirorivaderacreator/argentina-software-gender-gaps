-- Gold | Conformed sector dimension shared by every fact table.

select
    sector_code,
    sector_name_es,
    sector_name_en,
    sector_role,
    sector_role = 'benchmark' as is_benchmark
from {{ ref('stg_argendata__sector_catalog') }}
