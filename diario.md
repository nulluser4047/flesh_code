# FLESH//CODE

Diario de desarrollo • diciembre de 2026

Estoy desarrollando mi primer videojuego de lucha 2D. Voy a registrar las decisiones de diseño, las pruebas y los problemas que surjan en cada sesión. Trabajo con ayuda de ChatGPT y quiero aprender cómo funciona cada parte del juego, no solamente obtener un resultado jugable.

## 14 de diciembre — Diseño del juego

Empecé a definir un juego de lucha en 2D con estética anime y un mundo cyberpunk posapocalíptico. La historia gira en torno a la rebelión de las máquinas, la explotación de seres vivos y la inmortalidad artificial. Me interesa que el conflicto tenga un trasfondo ético y que los personajes no sean solamente luchadores.

Definí que el juego se llamará FLESH//CODE y que tendrá interfaz y diálogos en español e inglés. Organicé los documentos de diseño, historia («Suéltame»), mundo, cronología y personajes en Drive. La idea es construir el juego en Unity, pero antes quiero experimentar con prototipos pequeños para entender sus mecánicas.

## 15–16 de diciembre — Personajes y primeras pruebas

Fui probando distintos diseños para los seis personajes. Decidí mantener los modelos que me gustaron, con una estética claramente de anime. Reemplacé el caballo biomecánico por Cobre, un oso polar, para incorporar también la problemática de las especies amenazadas.

### Los primeros prototipos

v0.1 — Primera prueba de combate en HTML. Sirvió como exploración de la lógica del juego, pero los personajes y la presentación no representaban el diseño que buscaba.

v0.2 — Prueba de combate con Elías. Se incorporaron poses para experimentar con movimiento, ataques, saltos y daño. Los sprites todavía tienen problemas de coherencia entre poses y algunos se deforman. No quiero seguir incorporando animaciones de esa manera: será necesario conservar las proporciones, la ropa y los rasgos del modelo original.

v0.3 — Pantalla de inicio y selección de seis personajes con los retratos y cuerpos definidos. Quise separar esta etapa del combate para trabajar primero la identidad visual y la navegación. La prueba está hecha con HTML, CSS y JavaScript; todavía no es un proyecto funcional de Unity.

## 16 de diciembre — Primera música y sonido

Decidí que la banda sonora será synthwave y retrowave. Quiero un tema propio para cada pantalla y, más adelante, uno para cada personaje.

v0.4 — Se añadieron dos maquetas originales: «System Awakening», para el inicio (96 BPM), y «Choose Your Protocol», para la selección (116 BPM). El juego incluye efectos de sonido al pulsar Enter, recorrer personajes, confirmar y regresar. Las pistas se reproducen en bucle y el sonido se puede activar o silenciar.

Se conservaron los gráficos de la versión anterior. Se verificaron la decodificación de los dos audios, la sintaxis de JavaScript y la lógica de reproducción con una prueba simulada. Todavía queda pendiente escuchar el resultado y probarlo jugando en un navegador real. La música es una maqueta, no la mezcla definitiva.

### Archivos de esta versión

FLESH_CODE_Inicio_v04.html — prototipo autónomo con los recursos integrados.

01_System_Awakening.mp3 — música de inicio.

02_Choose_Your_Protocol.mp3 — música de selección.

### Próximos pasos

• Probar la pantalla de inicio y selección con auriculares y ajustar las dos pistas.

• Corregir los sprites de Elías sin cambiar su diseño.

• Definir cuatro ataques básicos independientes: puño corto, puño largo, patada corta y patada larga.

• Preparar las animaciones de salto, caída, daño y victoria.

• Comenzar las pruebas de combate en Unity una vez validada la interfaz.

### 16 de diciembre — Archivo del juego

Creé el repositorio público [flesh_code](https://github.com/nulluser4047/flesh_code) y el [proyecto de producción](https://github.com/users/nulluser4047/projects/4/views/1). Recuperé las cuatro versiones de navegador y separé los retratos, los cuerpos, las poses de Elías y la música. El [plan](../PLAN.md) reúne siete tareas con prioridades y criterios de cierre. Me queda comprobar la vinculación del tablero con las tareas.

## 16 de diciembre de 2026 — Sonido de inicio

v0.5 — Refuerzo de START con golpe grave, cinco notas ascendentes y eco. La música de selección entra gradualmente. Probé el cambio de pantalla con clic y Enter en Chrome y el regreso con Escape. Queda pendiente evaluar de oído el volumen del efecto.

## 16 de diciembre de 2026 — Segunda propuesta musical

La música de la primera prueba no me sonaba a retrowave. En la versión 0.6 cambié las dos pistas. After Dark (102 BPM) presenta la melodía desde el arranque. Midnight Circuit (120 BPM) acompaña la selección. Las dos tienen 24 compases, bajo en octavas, caja con reverberación cortada y sintetizadores estéreo. Conservé el efecto de START. Quiero escuchar la transición y decidir si esta dirección funciona para el juego.

## 16 de diciembre — Break the Code

Probé una idea de power metal a 172 BPM. Me gustó el aire de videojuego clásico de la [primera maqueta](../maquetas/Break_the_Code.mp3), pero los instrumentos sonaban demasiado MIDI. Para comparar preparé una [segunda mezcla](../maquetas/Break_the_Code_Band.mp3) con guitarras modeladas, vibrato, ataques distintos y batería con variaciones de tiempo e intensidad. Las dos son versiones virtuales. El juego sigue con la música de la 0.6.

## 16 de diciembre — Menú de modos y Neon Silence

En la 0.7 puse Break the Code (Band Mix) en la portada. Después de START suena Signal Path en el menú de modos. Para elegir personaje quería algo más tranquilo y probé Neon Silence a 90 BPM, con guitarra limpia y eco. Probé Historia, Combate local, Contra CPU y Entrenamiento en Chrome. En local puedo elegir dos personajes por turnos y volver atrás con Escape. La demo termina al confirmar. Queda desarrollar las partidas y el relato jugable.

## 16 de diciembre — Una identidad propia

Quise que lo primero que se viera fuera el nombre del juego, solo, en el centro de la pantalla negra. Dibujé las letras con cortes diagonales y repetí las dos barras rojas del logo en el menú. Para la portada elegí las miradas de Nara y Elías enfrentadas, con una trama de puntos como la de un manga impreso.

En la selección me gustó la idea de que el personaje recupere el color cuando paso por su retrato. También cambié la música. Neon Silence no me convencía, así que probé una versión más tranquila de la melodía de Break the Code. La llamé Still Pulse. En la 0.8 se puede elegir el modo y confirmar el personaje. El combate queda para otra etapa.

Al probar la 0.8 sentí que el logo desaparecía demasiado rápido. En la 0.8.1 alargué la apertura cuatro segundos. El fundido a negro dura casi cuatro segundos y puedo saltarlo con Enter o un clic.

## 16 de diciembre — La primera pelea en el andén

Hoy pude pasar de la selección de personajes al primer combate en el Andén 03. Elegí la estación de Nara porque ahí empieza su conflicto con los androides. En el fondo pasa el tren que ella quiere tomar. Antes de pelear, cada personaje tiene una frase y algunos rivales se responden.

Reuní los pasos de la pantalla VS al combate en una sola versión, la 0.15. Probé Historia con Nara contra LAR-3. Ganó el androide con 57 de vida. Al pedir la revancha, los dos volvieron a tener 100 y el reloj arrancó en 60 segundos.

Me queda revisar las animaciones. Elías tiene nueve poses de prueba y todavía comparte dibujos entre golpes. Los otros cinco usan su ilustración base con efectos de energía. La ruta de tres duelos es un primer ensayo de Historia.

## 16 de diciembre — Los seis luchadores ya tienen sprites

Al jugar la 0.15 me dio risa ver cómo se deslizaban por el andén. Parecían de cartón. En la 0.16 incorporé 96 dibujos, 16 por personaje. Ahora la piña corta, la piña larga y las dos patadas tienen poses distintas. El paso cambia según la distancia que recorre cada luchador.

Probé a Nara contra Elías en Entrenamiento. Al ver la patada alta noté que las chispas aparecían demasiado abajo y corregí su altura. Todavía quiero darle más movimiento a la guardia en reposo y dibujar una secuencia especial para cada uno.

## 17 de diciembre de 2026 — El Andén 03 de noche

De la portada me gustaba cómo se miraban Nara y Elías. Quise conservar eso y cambiar la luz de todo el juego. Para la versión 0.17 tomé como referencia dos fotos de calles con carteles de neón. El violeta domina el andén y se refleja en el piso mojado. Usé celeste y rosa para distinguir a los jugadores desde la selección hasta el combate, y verde para avisar que el especial está listo. Dejé la música anterior mientras elijo las pistas definitivas.

En las patadas me molestaba que la pierna quedara tan rígida. Trabajé la flexión de la rodilla antes del golpe y la vuelta a la guardia. Sumé una patada corta agachada y una barrida para cada personaje. También agregué el doble salto. Puedo elegir cuándo dar el segundo impulso mientras estoy en el aire.


## 20 de diciembre de 2026 — Combate aéreo y arena de Vera (v0.25)

El refugio original tenía muebles en el plano del combate; ahora la pelea ocurre en un espacio de entrenamiento despejado, mientras los diálogos conservan el refugio original. Añadí estados de salto y ataque aéreo a la CPU, con distintos ritmos de salto según el personaje, posibilidad de doble salto, contraataques, combos y ventanas para responder. Creé 45 poses nuevas: salto, puñetazo y patada en el aire para los quince luchadores. Probé la lógica con los quince personajes; aún falta pulir la fluidez y el equilibrio mediante partidas reales.


## 20 de diciembre — Guion completo del modo Historia (v0.26)

Quiero que las peleas surjan de decisiones y conflictos de los personajes, no de pruebas repetidas de fuerza. Reescribimos las quince perspectivas con nueve duelos cada una, más narración y conversaciones antes y después del combate, y definimos las alianzas, responsabilidades y cambios de lealtad. Elías continúa reservado como jefe final y su historia se desbloquea después de siete campañas. Se mantienen los efectos de sonido sin voces, expresiones y fondos, y la jugabilidad de la v0.25.1.
