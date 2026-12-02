# Diseño de los prompts

El catálogo se probó en **tres entornos de Dynatrace** (un entorno de demostración y dos de clientes reales,
con distinta cobertura de módulos) y se iteró durante cinco versiones. Este documento resume las reglas que
salieron de esas pruebas; no incluye datos de ningún cliente.

## Reglas

1. **Una dimensión por prompt.** Los prompts con una sola pregunta salen mejor que los que mezclan varias
   (por ejemplo, navegador + dispositivo + país se dividió en dos prompts).
2. **Medidas directas, no derivadas.** Mejor «uso medio y pico» que «margen por réplica» o «días hasta
   agotarse»: las magnitudes calculadas fallan si falta alguna métrica base.
3. **Fija la unidad y la base de comparación en el propio prompt** («en milisegundos», «porcentaje sobre lo
   solicitado»). Sin ello aparecen errores de unidad de hasta 1.000×.
4. **Separa evidencia de hipótesis** con una estructura («Observado: … / Hipótesis: …»). Pedir «no especules»
   no funciona; pedir la estructura sí.
5. **Permite «menos de 5».** «Si hay menos de 5 casos reales, devuelve solo esos» evita rellenar el top 5.
6. **Mantén «si no hay X, dilo explícitamente».** Es lo más eficaz para módulos ausentes: ningún prompt
   inventó una respuesta cuando faltaba el módulo.
7. **No concluyas «sin datos» tras mirar una sola fuente.** Pide comprobar al menos dos (por ejemplo, el
   campo del problema y RUM).
8. **Ventanas con números, no con fechas** («últimos 14 días frente a los 30 anteriores»), para que el
   prompt siga siendo válido en cualquier momento.
9. **Pide recuento y fuente** cuando la cifra se vaya a citar, para detectar incoherencias entre prompts.
10. **Fija el criterio de orden** cuando pueda faltar la métrica principal («si no hay usuarios afectados,
    ordena por duración y número de entidades»); si no, el top cambia entre ejecuciones.
11. **Excluye el ruido propio de la plataforma** (por ejemplo, los servicios sintéticos de Dynatrace) en los
    rankings de servicios.
12. **Solo lectura y ≤ 300 caracteres**, en los tres idiomas (`python -m assist_prompts check` lo comprueba).
    Los prompts consultan y analizan; nunca piden cambios en el entorno.

## Modos de fallo observados

| Modo | Causa en el prompt | Mitigación |
|---|---|---|
| Unidades incorrectas | Se piden tiempos o magnitudes sin fijar unidad | Regla 3 |
| Magnitud derivada inexistente o inflada | Se pide una cifra calculada en vez de una medida | Regla 2 |
| Varias dimensiones en una respuesta | Prompt demasiado ancho | Regla 1 |
| Top 5 rellenado sin casos reales | No se permite «menos de 5» | Regla 5 |
| Causa raíz especulada | «Basa la causa solo en datos observados» no basta | Regla 4 |
| Falso «sin datos» | Se mira un solo campo | Regla 7 |
| Cifras distintas para lo mismo | Fuentes y ventanas distintas | Regla 9 |
| Ventanas mal definidas | Fechas de calendario ambiguas | Regla 8 |
| Orden distinto entre ejecuciones | Criterio de orden no fijado | Regla 10 |
| Respuestas cortadas | Respuestas muy largas | Prompts acotados |

El modelo no es determinista: los datos suelen ser estables, pero el orden o la selección pueden variar
entre ejecuciones si el prompt no los fija.

## Resultado de las pruebas (versión 5 del catálogo)

En el entorno de mayor cobertura (nube, Kubernetes, vulnerabilidades; sin RUM, SLOs ni bases de datos
instrumentadas), de 44 prompts: **32 correctos, 3 con matices, 9 sin datos bien declarados** (módulo
ausente, indicado con claridad por Assist) y ninguno fallido ni bloqueado.

Quedan sin validar de extremo a extremo los prompts que dependen de RUM y de bases de datos instrumentadas.

## Información sensible

Algunos prompts pueden devolver datos sensibles del propio entorno (recursos expuestos a internet, patrones
de error en logs que incluyan credenciales). Se mantienen en el catálogo por su valor, marcados con
`sensitive: true`, y el pie de la página y del PDF avisa de que hay que revisar las respuestas antes de
compartir pantalla.
