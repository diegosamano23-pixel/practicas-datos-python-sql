- Paso 1
    - Sin roles muestra:
        | responsable           | Ventas   | Filas |
        |:----------------------|:---------|:------|
        | Responsable de tienda | 7915     | 51    |  
        | Responsable de web    | 5375     | 51    |
        | Total                 | 13290    | 102   |

- Paso 2
    | Prueba       | Ventas   | Filas   | Filas de la tabla visual   | ¿Esperado?   |
    |:-------------|:---------|:--------|:---------------------------|:-------------|
    | Tienda       | 7915     | 51      | 1                          | Sí           |
    | Web          | 5375     | 51      | 1                          | Sí           |
    | Tienda y web | 13290    | 102     | 2                          | Sí           |

    - Roles
        - Tienda: canales: [canal] == "tienda" 
        - web: canales: [canal] == "web"
        
- Con el control con script de python se obtuvo:
    Filas de ventas cargadas:  102
    El importe total en tienda es: $ 7915
    El importe total en web es: $ 5375
    Filas en tienda:  51
    Filas en web:  51
    Total importe: $ 13290
    Total filas:  102

| Persona                                     | Qué necesita ver                                            | Rol RLS                                                                      | Rol en el área de trabajo   | Por qué             |
|:--------------------------------------------|:------------------------------------------------------------|:-----------------------------------------------------------------------------|:----------------------------|:--------------------|
| La gerente                                  | Todo (ambos canales, totales generales y comparativos)      | Todos (TRUE())                                                               | Visor                       | Con el rol Todos (TRUE()) ve todas las filas sin depender de un rol que omita RLS, y como Visor el filtro RLS sí aplica y cumple mínimo privilegio sin dar permisos de edición.                                             |
| La responsable de tienda                    | Solo ventas y métricas del canal tienda (7,915)             | Tienda (canales[canal] = "tienda")                                           | Visor                       | Aplica mínimo privilegio restringiéndola solo a tienda; como Visor le aplica el filtro RLS y no puede editar ni administrar el espacio.                                                                                     |
| El responsable de web                       | Solo ventas y métricas del canal web (5,375)                | Web (canales[canal] = "web")                                                 | Visor                       | Aplica mínimo privilegio restringiéndolo solo a web;como Visor le aplica el filtro RLS y no puede modificar el contenido.                                                                                                  |
| El analista que mantiene y edita el informe | Todo el modelo y el informe para mantenimiento y validación | No aplica RLS por su rol de área de trabajo (no se le restringe con rol RLS) | Colaborador                 | Colaborador es el rol mínimo que permite editar y publicar contenido en el área de trabajo sin dar permisos para administrar el espacio ni gestionar accesos de otros; al ser colaborador, no le aplica la restricción RLS. |

- Al no publicar el informe en el servicio de Power BI, no comprobé la asignación real de usuarios y grupos de correo a los roles RLS en producción, la actualización programada ni el comportamiento real de los permisos en el área de trabajo publicada frente a las pruebas locales en Desktop.