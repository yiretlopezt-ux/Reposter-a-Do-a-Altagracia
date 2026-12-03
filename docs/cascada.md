# Tres reglas decididas por la cascada o la especificidad

1. **Clase contra elemento.** `h1, h2, h3, p { margin-block: 0 … }` (0,0,1) pierde frente a `.tarjeta__precio { margin-bottom: 0 }` (0,1,0). Medido: 0 px en el precio y 8 px en `.portada__etiqueta`.
2. **Mismo peso, decide el orden.** `.boton--secundario` (0,1,0) va después de `.boton` (0,1,0); igual con `:hover` (0,2,0). Invertirlo haría que el hover primario pise al secundario.
3. **Las media queries no suman especificidad.** `.tarjetas` dentro de 40em y 60em vence a la base solo por ir después. Medido: 1, 2 y 3 columnas a 375, 768 y 1280 px.
