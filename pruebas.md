# SmartRoute 2.0 — Pruebas del componente
Ginneth Sanchez | Actividad 3

Ejecución local: python modelo.py. División estratificada 75/25 con semilla 42; árbol de profundidad máxima 5 y mínimo 5 muestras por hoja.

| Prueba | Resultado |
|---|---|
| Datos sin nulos ni duplicados | Aprobada |
| Separación entrenamiento/prueba | 450 / 150 |
| Cantidad y clases válidas de predicciones | Aprobada |
| Exactitud árbol | 106/150 = 70,7 % |
| Referencia de clase mayoritaria | 61/150 = 40,7 % |

Matriz de confusión (filas reales, columnas predichas):

| | Alta | Baja | Media |
|---|---:|---:|---:|
| Alta | 23 | 1 | 13 |
| Baja | 0 | 38 | 14 |
| Media | 8 | 8 | 45 |

F1 macro: 0,71. El árbol supera la referencia por 30 puntos porcentuales en esta muestra. La evaluación es sintética y no demuestra capacidad predictiva sobre el transporte real. No se ha integrado el clasificador con A*.
