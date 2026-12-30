# Ventana de contexto vs. memoria

Guion aportado por el usuario. Duración estimada: 45–55 segundos.

Que un chat «recuerde» tu última frase no significa que tenga memoria real. Por defecto, un modelo base no conserva estado entre llamadas: cada turno es casi como empezar de cero con un resumen pegado.

La ventana de contexto es su mesa de trabajo, como la RAM: todo lo que cabe ahí en ese momento. La memoria es el archivo o el disco duro: dónde guardas datos fuera de la conversación para traerlos cuando toca.

El error típico es inflar el contexto con PDFs enormes esperando milagros. Cuando la mesa se llena, la atención se diluye, suben los costes y los detalles clave del medio se pierden con facilidad.

En producción suele ganar la combinación: recuperar solo lo relevante, guardar hechos estables aparte y limpiar el ruido.

Contexto no es memoria: es lo que cabe sobre la mesa. En ByteVsAI la desmontamos paso a paso.
