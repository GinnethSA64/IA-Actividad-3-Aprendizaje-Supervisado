# Mapa conceptual — SmartRoute 2.0
```mermaid
flowchart TD
 A[SmartRoute: transporte masivo] --> B[Actividad 2: A* y reglas]
 A --> C[Actividad 3: aprendizaje supervisado]
 C --> D[Dataset etiquetado simulado]
 D --> E[Variables de servicio]
 D --> F[Congestión: baja, media, alta]
 E --> G[Entrenamiento 75%]
 F --> G
 G --> H[Árbol de decisión]
 H --> I[Evaluación con 25% de datos]
 I --> J[Exactitud y matriz de confusión]
 H --> K[Clasificación de nuevos casos]
 K --> L[Posible apoyo futuro a selección de rutas]
```
