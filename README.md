# SmartRoute 2.0
## Actividad 3 - Métodos de aprendizaje supervisado
**Ginneth Sanchez — Trabajo individual**

Continuación de [SmartRoute, Actividad 2](https://github.com/GinnethSA64/IA-Actividad-2---B-squeda-y-sistemas-basados-en-reglas), que recomendaba rutas mediante A* y reglas. Esta versión clasifica la congestión con un árbol de decisión; la integración con A* queda como trabajo futuro.

## Ejecución
```bash
python -m pip install -r requirements.txt
python generar_datos.py
python modelo.py
```

## Entregables
- [Dataset](datos.csv)
- [Generador](generar_datos.py)
- [Modelo Python](modelo.py)
- [Descripción de datos](descripcion_datos.md)
- [Pruebas](pruebas.md)
- [Mapa conceptual](mapa_conceptual.md)
- [Guion de video](guion_video.md)

## Resultados
600 registros sintéticos; 450 de entrenamiento y 150 de prueba. Exactitud: 70,7 % frente a 40,7 % de la referencia mayoritaria. No son mediciones oficiales ni validación operativa.

## Referencia bibliográfica indicada en la actividad
Palma Méndez, J. T. (2008). Inteligencia artificial: métodos, técnicas y aplicaciones. McGraw-Hill España. Capítulo 17 (lectura pendiente de verificación directa).

Video: pendiente de grabación y publicación por la estudiante.
