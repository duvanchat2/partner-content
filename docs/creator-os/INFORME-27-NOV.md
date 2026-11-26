# Creator OS · Informe para Kenny (viernes 27-11-2026)

> **BORRADOR** (26-11). Lo marcado *[por completar]* todavía no se ha probado. Aquí no va nada que no hayamos probado o medido. El detalle de las pruebas del 25 y 26-11 está en [PRUEBA-26-NOV.md](PRUEBA-26-NOV.md).

## En una frase

Creator OS ya funciona con un cliente de prueba (la Dra. Laura, una odontóloga inventada): su plataforma con su nombre, sus colores, su cerebro de marca y sus 17 agentes. Falta probarlo en el computador de un cliente nuevo, de cero, para decir cuánto tarda la instalación completa.

---

## 1. Lo que ya funciona

| Qué | Cómo está | Probado |
|---|---|---|
| **Su plataforma con su marca** | Se publica desde la cuenta de Claude del cliente, con su nombre y sus colores | ✅ 25-11, en nuestra cuenta |
| **Su cerebro de marca** | Sale de su documento de marca (MD) y lo leen todos sus agentes | ✅ |
| **Sus 17 agentes** | Director creativo, Project manager, Calidad, Estratega, Referenciador, Viralidad, Analizador, Actualizaciones, Banco de ideas, Guionista, Historias, Editor, Carruseles, Diseñador, Gerente de redes, Community y Director, más el Guía de la plataforma | ✅ Los 17 aparecen en su edificio. 14 se probaron contestando con la marca del cliente |
| **Edición de videos** | El cliente pone su video en una carpeta, lo pide en la plataforma y su editor le devuelve el clip cortado y con subtítulos, para aprobar o pedir cambios | ✅ En el computador de Duvan (Windows) |
| **"Antes de empezar"** | En Inicio, el cliente ve qué le falta para arrancar y qué funciona sin cada pieza | ✅ 25-11, visto en la app |
| **Taller de video** | El cliente pide sus videos editados y los aprueba en la misma pantalla | ✅ La pantalla se ve bien (25-11). ✅ 26-11, desde la app de escritorio: el cliente pidió un clip desde el Taller y en 7 minutos y medio lo tenía listo para aprobar; Aprobar se guardó y la oficina programó el clip en el calendario |
| **Cadenas de agentes** | El cliente manda un pedido que pasa solo de un agente a otro (por ejemplo, Idea a guion: Banco de ideas → Guionista → Jefe de Calidad) | ✅ 26-11: cada agente le pasó el trabajo al siguiente y la cadena terminó en 3 min 27 s con la revisión de Calidad |
| **Recorrido guiado** | 8 pasos que muestran la plataforma, con botón para saltarlo | *[por completar]* |
| **Rutinas** | Lo que la oficina hace sola (por ejemplo, el reporte diario), que el cliente prende, apaga y cambia de hora | ✅ En la plataforma. ✅ 25-11: la oficina corrió el reporte diario y dejó anotado cuándo corrió y que salió bien |
| **Mejoras sin reinstalar** | Las versiones nuevas le llegan al cliente con un solo paso. Hoy va la versión 0.2.0 | ✅ 25-11 y 26-11: la plataforma se actualizó en el mismo link y la marca, el cerebro y las rutinas del cliente quedaron iguales |

## 2. Cuánto tarda

**Medido en el computador de Duvan** (Windows, sin tarjeta gráfica):

| Qué | Tiempo |
|---|---|
| De un video de 5 minutos a un clip listo para aprobar | **unos 8 minutos** |
| De eso, entender lo que se dice en el video | 4 a 5 minutos; en la prueba del 25-11, 5 a 10 minutos (es la parte más lenta) |
| **Pedir un clip desde el Taller y tenerlo listo para aprobar (26-11, video de 53 s)** | **7 min 27 s**: 2 min esperando la vuelta de la oficina y 5 min 16 s de trabajo |
| Cortar y subtitular un clip de 24 segundos | 40 a 60 segundos |
| Preparar la vista previa para aprobar | 9 a 14 segundos |
| Dejar el resultado en la plataforma | alrededor de 1 minuto |
| Publicar la plataforma de un cliente nuevo | menos de 3 minutos |
| Cargarle su marca, su cerebro y sus 17 agentes | 35 segundos |
| **Instalación en un computador sin nada (25-11)** | **unos 10 a 13 minutos de máquina**: bajar el programa 0,5 a 1 min, prepararlo 1,5 min, instalar lo que usa 4 a 8 min, revisar requisitos 1 min, publicar la plataforma 1 min, cargar al cliente 45 s |
| Lo mismo contando al agente leyendo y decidiendo cada paso | cerca de 1 hora (en la prueba se cayó un disco a mitad y hubo que repetir) |
| **Cadena «Idea a guion»: 5 ideas, un guion y su revisión (26-11)** | **3 min 27 s**: Banco de ideas 1 min 1 s, Guionista 36 s, Calidad 37 s, más el paso de uno a otro |
| Actualizar la plataforma de un cliente a la versión nueva | 25-11: 5 min 38 s en total (publicarla, 1 min 16 s). 26-11: 1 min 56 s |
| Una vuelta de la oficina con una rutina (25-11) | 1 min 11 s |
| **En un Mac** | *[sin medir: necesitamos un Mac para la prueba]* |

## 3. Lo que falta

1. **Instalarlo en una cuenta de Claude nueva.** El 25-11 se instaló de cero en una carpeta limpia, pero con la cuenta de Duvan. Encontramos y arreglamos un fallo que impedía transcribir en instalaciones nuevas.
2. **Hacer más rápido el paso de entender el video:** hoy tarda unas 6 veces la duración del video en un computador sin tarjeta gráfica. Opciones: un servicio externo (AssemblyAI) o un modelo más liviano.
3. **Probarlo en un Mac.** Hasta ahora todo se probó en Windows.
4. **Probarlo como app propia («Install as app»):** que el cliente lo abra como una app aparte y no como una página dentro de Claude. *Pendiente: no se ha probado, y lo tiene que hacer una persona.*
5. **Un video real:** el ensayo completo con un video de verdad, hablando a cámara.
6. **Los agentes que usan Instagram** (Referenciador, Analizador y Community): probarlos con una cuenta de Instagram de prueba.
7. **Los 6 videos de "Cómo se usa":** hay que grabarlos.

**Resuelto el 26-11 · La plataforma no guardaba.** El 25-11, en el panel lateral de la app de Claude, la plataforma se veía bien, pero al enviar un pedido o aprobar un clip no guardó nada ni mostró ningún aviso. El 26-11, desde la app de escritorio con la plataforma en grande, se guardaron el pedido, Aprobar y la cadena de agentes. Desde ese día la plataforma avisa si un cambio no se guarda y deja dar el permiso con un botón. No sabemos la causa de lo que pasó el 25-11.

## 4. Lo que necesitamos que decidas

1. **Agentes de Viralidad y Aprendizaje:** el de Viralidad ya está creado y el de Aprendizaje no. ¿Entran en la primera versión? *Nuestra recomendación: Viralidad sí, Aprendizaje después.*
2. **Para la Fase 2 (la versión en servidor propio):**
   - ¿quién paga la IA? *Recomendamos que cada cliente use su propia cuenta.*
   - ¿qué dominio usamos?
   - ¿quién queda a cargo del servidor?
3. **¿Las mejoras después de los 30 días de soporte se cobran aparte?**
4. **¿Cuál es el primer cliente real y en qué fecha lo instalamos?**

## 5. Lo que mostramos el viernes

1. La plataforma de la Dra. Laura: su nombre, sus colores y su cerebro de marca.
2. Hablarle a uno de sus agentes, por ejemplo el Guionista.
3. "Edita mi video": aparece el clip y se aprueba (probado el 26-11 desde la app de escritorio).
4. Una cadena de agentes: de una idea a un guion revisado por Calidad, en unos 3 minutos y medio.
5. Una rutina automática.
6. Cuánto tarda instalarlo. *[por completar]*
