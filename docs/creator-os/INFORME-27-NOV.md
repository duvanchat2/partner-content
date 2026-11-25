# Creator OS · Informe para Kenny (viernes 27-11-2026)

> **BORRADOR** (25-11). Lo marcado *[por completar]* se llena con las pruebas del 25 y el 26 de noviembre. Aquí no va nada que no hayamos probado o medido.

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
| **Taller de video** | El cliente pide sus videos editados y los aprueba en la misma pantalla | ✅ La pantalla se ve bien (25-11). *[por completar: enviar un pedido y que llegue a su editor]* |
| **Recorrido guiado** | 8 pasos que muestran la plataforma, con botón para saltarlo | *[por completar]* |
| **Rutinas** | Lo que la oficina hace sola (por ejemplo, el reporte diario), que el cliente prende, apaga y cambia de hora | ✅ En la plataforma |
| **Mejoras sin reinstalar** | Las versiones nuevas le llegan al cliente con un solo paso. Hoy va la versión 0.2.0 | *[por completar: se prueba en la cuenta limpia]* |

## 2. Cuánto tarda

**Medido en el computador de Duvan** (Windows, sin tarjeta gráfica):

| Qué | Tiempo |
|---|---|
| De un video de 5 minutos a un clip listo para aprobar | **unos 8 minutos** |
| De eso, entender lo que se dice en el video | 4 a 5 minutos; en la prueba del 25-11, 5 a 10 minutos (es la parte más lenta) |
| Cortar y subtitular un clip de 24 segundos | 40 a 60 segundos |
| Preparar la vista previa para aprobar | 9 a 14 segundos |
| Dejar el resultado en la plataforma | alrededor de 1 minuto |
| Publicar la plataforma de un cliente nuevo | menos de 3 minutos |
| Cargarle su marca, su cerebro y sus 17 agentes | 35 segundos |
| **Instalación en un computador sin nada (25-11)** | **unos 10 a 13 minutos de máquina**: bajar el programa 0,5 a 1 min, prepararlo 1,5 min, instalar lo que usa 4 a 8 min, revisar requisitos 1 min, publicar la plataforma 1 min, cargar al cliente 45 s |
| Lo mismo contando al agente leyendo y decidiendo cada paso | cerca de 1 hora (en la prueba se cayó un disco a mitad y hubo que repetir) |
| **En un Mac** | *[sin medir: necesitamos un Mac para la prueba]* |

## 3. Lo que falta

1. **Instalarlo en una cuenta de Claude nueva.** El 25-11 se instaló de cero en una carpeta limpia, pero con la cuenta de Duvan. Encontramos y arreglamos un fallo que impedía transcribir en instalaciones nuevas.
2. **Hacer más rápido el paso de entender el video:** hoy tarda unas 6 veces la duración del video en un computador sin tarjeta gráfica. Opciones: un servicio externo (AssemblyAI) o un modelo más liviano.
3. **Probarlo en un Mac.** Hasta ahora todo se probó en Windows.
4. **Probarlo como app de escritorio:** que el cliente lo abra como una app propia y no como una página. *[por completar: prueba del 25-11]*
5. **Un video real:** el ensayo completo con un video de verdad, hablando a cámara.
6. **Los agentes que usan Instagram** (Referenciador, Analizador y Community): probarlos con una cuenta de Instagram de prueba.
7. **Los 6 videos de "Cómo se usa":** hay que grabarlos.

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
3. "Edita mi video": aparece el clip y se aprueba.
4. Una rutina automática.
5. Cuánto tarda instalarlo. *[por completar]*
