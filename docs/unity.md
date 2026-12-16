# Primer combate en Unity

FLESH//CODE | Plan de práctica y bitácora de desarrollo

Objetivo de la primera versión. Dos luchadores se enfrentan en un escenario lateral. Pueden acercarse, separarse, atacar y cubrirse. Se puede ganar una ronda y volver a jugar. Este es el plan de trabajo para construir esa versión.

## Primera práctica en papel

Una escena de tres dibujos. Elijo a Elías, Bruno o Nara. En el primer dibujo prepara un movimiento. En el segundo llega al punto de contacto. En el tercero recupera el equilibrio. Dibujo al rival en el mismo lugar en las tres viñetas.

La pregunta que quiero responder. Si tapo el segundo dibujo, ¿alguien que vea el primero puede adivinar hasta dónde llegará el golpe? Si la postura lo anuncia demasiado tarde, puedo cambiar el dibujo antes de programar nada.

## Primera sesión en Unity

Para empezar basta con un proyecto 2D, una escena llamada Andén y dos rectángulos de distinto color. Puedo usar a Bruno y a Nara para ensayar el movimiento antes de decidir quién se enfrenta en la historia.

Armo la escena. Coloco una franja horizontal como piso y los dos rectángulos sobre ella. Les pongo los nombres Luchador y Rival. Al ejecutar la escena, los dos deben verse de cuerpo entero.

Pruebo un solo movimiento. Elijo dos teclas para que Luchador se desplace a izquierda y derecha. En la primera prueba, Rival se queda quieto. Al soltar la tecla, Luchador debe detenerse.

Cambio una sola cosa. Dejo la velocidad como un valor editable. Hago dos pasadas desde la misma marca, una con velocidad 3 y otra con velocidad 6. Comparo cuánto tardo en recorrer la misma distancia.

Cierro la prueba. Guardo la escena y anoto qué velocidad prefiero y por qué. Antes de agregar el salto intento explicar qué dato lee el programa y qué cambia en pantalla.

La cuenta detrás del movimiento. Si recorro 3 unidades por segundo hacia la derecha durante medio segundo, avanzo 1,5 unidades. La cuenta que después voy a escribir en C# es dirección × velocidad × tiempo transcurrido desde el cuadro anterior. Para ir a la izquierda uso −1, para quedarme quieta uso 0 y para ir a la derecha uso 1.

## De la caminata al primer duelo

El orden de las pruebas me permite saber qué cambió. Si algo falla, vuelvo a la última que funcionaba y cambio un valor por vez.

Distancia. Impido que los dos cuerpos se atraviesen o salgan del escenario. Pruebo empujarlos contra ambos extremos.

Contacto. Marco la zona que recibe un golpe y la zona que alcanza la mano. El rival pierde vida solo cuando ambas se cruzan durante el momento activo del ataque.

Defensa. Repito la prueba a la misma distancia con la guardia levantada. Para esta primera versión, cubrirse a tiempo evita el daño.

Ronda. Pruebo con 30 puntos de vida y golpes de 10. El tercer acierto termina la pelea. Al reiniciar, ambos recuperan la vida y vuelven a sus posiciones.

Segundo jugador. Asigno controles distintos al otro luchador y pruebo ambos lados de la pantalla. Registro si alguno tiene una ventaja por dónde empieza.

## Cómo darle ritmo a un golpe

En una prueba a 60 cuadros por segundo, un movimiento de 18 cuadros dura tres décimas de segundo. Estos valores son un ejemplo para experimentar.

Preparación, cuadros 1 al 6. El cuerpo anuncia el movimiento. El rival todavía puede reaccionar.

Contacto, cuadros 7 al 9. La mano alcanza al rival. Un mismo golpe descuenta vida una sola vez aunque lo toque durante los tres cuadros.

Recuperación, cuadros 10 al 18. El luchador vuelve a la guardia. Si falló, queda expuesto.

Experimento. Repito diez veces el movimiento. Después agrego seis cuadros a la preparación y mantengo igual todo lo demás. ¿Cuántas veces consigo defenderme en cada versión? ¿Cuál se siente mejor?

## Preparar el juego para dos idiomas

Primera versión. Escribo los textos en español neutro. Más adelante agregaré el inglés. El título FLESH//CODE y los nombres de los personajes se conservan en ambos idiomas.

Cómo funciona. Cada texto tendrá una clave que lo identifica. El código de combate pedirá la clave y la interfaz mostrará el texto en el idioma seleccionado. Si falta una traducción, se mostrará la versión en español.

Un ejemplo con la historia. Elías le pide al arnés que lo suelte, Bruno escucha su propia voz grabada y Nara le pide a Bruno que le suelte la mano. Los tres dicen «Suéltame». Cada intervención tendrá una clave distinta, porque la urgencia, la voz y la traducción pueden cambiar según la escena.

Claves para la primera prueba. Usaré «laboratorio.elias.soltar», «grabacion.bruno.soltar» y «anden.nara.soltar». El registro de cada línea incluirá quién habla, a quién se dirige y en qué momento aparece.

Menús y combate. Reservaré claves para las opciones «Jugar», «Idioma», «Pausa» y «Revancha», los avisos de ronda y los subtítulos. Los dibujos del escenario quedarán libres de texto que necesite traducción.

Cómo comprobarlo. Al cambiar el idioma en pausa, la vida, el tiempo y la posición de ambos luchadores deben mantenerse. Comprobaré que los textos quepan en pantalla y que el juego recuerde la elección al volver a abrirlo.

## Bitácora

Copio estas líneas al final del documento cada vez que termino una sesión. Una captura o un dibujo también sirven para registrar un cambio.

Fecha y escena

Qué quería lograr

Qué probé y qué esperaba que pasara

Qué pasó en pantalla

Qué entendí y cómo lo explicaría con mis palabras

Qué quiero cambiar la próxima vez

Índice del proyecto     /     Fichas de personajes