# SmartRoute 2.0 — Descripción de datos
Ginneth Sanchez | Actividad 3 | Trabajo individual

La actividad 2 empleaba estaciones y conexiones demostrativas para buscar rutas con A*. Para incorporar una estimación de congestión se requieren observaciones etiquetadas. Fuentes candidatas: [Datos Abiertos Bogotá](https://datosabiertos.bogota.gov.co/) (demanda y operación), [TransMilenio](https://www.transmilenio.gov.co/) (información de servicio) y registros de validaciones, despacho y retrasos del operador. No se han descargado ni verificado conjuntos específicos de estas fuentes.

Se usa una muestra sintética de 600 filas, reproducible con semilla 42. Cada fila representa una situación hipotética de servicio; no corresponde a una estación ni fecha real.

| Variable | Tipo | Descripción |
|---|---|---|
| hora | entero | Hora del día, 5 a 22 |
| laboral | binaria | 1 laboral, 0 no laboral |
| pasajeros | entero | Demanda simulada, 0 a 150 |
| buses | entero | Buses disponibles, 2 a 9 |
| retraso | entero | Retraso en minutos, 0 a 15 |
| congestion | categórica | Etiqueta objetivo: baja, media, alta |

La etiqueta se construye con el índice pasajeros - 5*buses + 2*retraso + ruido normal (desviación 12). Baja: índice menor de 20; media: de 20 a menos de 55; alta: desde 55. Los umbrales son supuestos académicos, no normas oficiales. El modelo no recibe el índice ni el ruido como variables. Para uso real se requiere validar con mediciones independientes y una definición operacional de congestión.
