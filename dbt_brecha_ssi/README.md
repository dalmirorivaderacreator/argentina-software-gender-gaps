# dbt project — `contar_con_datos_ssi`

Medallion-style dbt + DuckDB pipeline (raw → staging → intermediate → marts) over ArgenData
files 14, 15 and 16. Full documentation — business problem, lineage (DAG), tests and run
instructions — is in the [repository README](../README.md).

Quick start (from this folder, with the root virtual environment active):

```bash
dbt build --profiles-dir .                                            # seed + run + test
dbt docs generate --profiles-dir . && dbt docs serve --profiles-dir . # docs + lineage UI
```
