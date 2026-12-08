"""Cuerpo completo del reporte de Práctica Ocho: Barra de Navegación Inferior con Jetpack Compose."""

from __future__ import annotations

from pathlib import Path

from styles import (
    FONT_MAIN,
    _set_run_font,
    add_body_para,
    add_code_block,
    add_figure,
    add_h1,
    add_h2,
    add_numbered_item,
    add_runin_para,
    add_styled_table,
)


def _add_apa_ref(doc, parts) -> None:
    p = doc.add_paragraph(style="APA_Reference")
    for item in parts:
        if isinstance(item, str):
            r = p.add_run(item)
            _set_run_font(r, FONT_MAIN, size_pt=10.5, bold=False, italic=False)
        else:
            text, style = item
            r = p.add_run(text)
            _set_run_font(
                r,
                FONT_MAIN,
                size_pt=10.5,
                bold=(style == "bold"),
                italic=(style == "italic"),
            )


def build_body(doc, assets_dir: Path) -> None:
    assets_dir = Path(assets_dir)

    # =========================================================================
    # 1. INTRODUCCIÓN
    # =========================================================================
    add_h1(doc, "1. Introducción", page_break=False)

    add_h2(doc, "1.1 Contextualización")
    add_body_para(
        doc,
        [
            "En el diseño de aplicaciones móviles modernas para Android, la navegación de nivel "
            "superior determina la facilidad con la que el usuario accede a las secciones clave de un "
            "producto digital. Las directrices de Material Design 3 recomiendan la ",
            ("barra de navegación inferior", "bold"),
            " (",
            ("Bottom Navigation Bar", "italic"),
            ") para dispositivos compactos cuando existen entre tres y cinco destinos primarios "
            "equivalentes en jerarquía, debido a su ubicación ergonómica en la zona natural del "
            "pulgar (Material Design, 2024). Con la adopción de ",
            ("Jetpack Compose", "bold"),
            ", la construcción de este patrón abandonó los menús XML estáticos y pasó a un modelo "
            "100% declarativo en Kotlin."
        ],
    )
    add_body_para(
        doc,
        [
            "En el enfoque imperativo heredado del sistema de vistas Android, integrar una barra "
            "inferior requería declarar un ",
            ("BottomNavigationView", "code"),
            " en XML, definir un archivo adicional en ",
            ("res/menu/", "code"),
            ", administrar transacciones de ",
            ("FragmentManager", "code"),
            " y sincronizar manualmente insignias mediante ",
            ("BadgeDrawable", "code"),
            ". En contraste, Material 3 para Jetpack Compose ofrece los composables ",
            ("Scaffold", "code"),
            ", ",
            ("NavigationBar", "code"),
            ", ",
            ("NavigationBarItem", "code"),
            " y ",
            ("BadgedBox", "code"),
            ", donde la pestaña activa, los íconos y los contadores de notificaciones reaccionan "
            "automáticamente a partir de un único estado observable (Android Developers, 2025; "
            "Easy Tuto, 2024)."
        ],
    )

    add_h2(doc, "1.2 Planteamiento del problema u objeto de estudio")
    add_body_para(
        doc,
        [
            "El objeto de estudio de la ",
            ("Práctica Ocho", "bold"),
            " es el diseño, implementación y validación de una ",
            ("barra de navegación inferior en Jetpack Compose", "bold"),
            " aplicada a una aplicación Android real desarrollada en Android Studio. Aunque mostrar "
            "tres íconos en la parte inferior de una pantalla parece trivial, una implementación "
            "profesional debe resolver tres retos de ingeniería frecuentes: (a) evitar el solapamiento "
            "del contenido con las barras del sistema y la barra inferior mediante ",
            ("innerPadding", "code"),
            " y ",
            ("enableEdgeToEdge()", "code"),
            "; (b) preservar la pestaña seleccionada y las preferencias visuales ante rotaciones de "
            "pantalla mediante ",
            ("rememberSaveable", "code"),
            "; y (c) mantener sincronizado en tiempo real el contador de notificaciones del "
            "componente ",
            ("BadgedBox", "code"),
            " bajo el patrón de flujo unidireccional de datos (UDF)."
        ],
    )

    add_h2(doc, "1.3 Objetivos")
    add_runin_para(
        doc,
        "Objetivo general.",
        [
            "Desarrollar en Android Studio una aplicación móvil con Kotlin y Jetpack Compose "
            "(Material Design 3) que implemente una barra de navegación inferior funcional, "
            "reactiva y modular, respaldada por pruebas unitarias, ejecución en emulador Android "
            "y publicación en un repositorio de GitHub."
        ],
    )
    add_runin_para(
        doc,
        "Objetivos específicos.",
        [
            "Para alcanzar el propósito general se establecieron los siguientes objetivos técnicos:"
        ],
    )
    add_numbered_item(
        doc,
        1,
        "Modelar el catálogo de destinos y el estado:",
        [
            "Definir las clases de datos inmutables ",
            ("NavItem", "code"),
            ", ",
            ("NotificationMessage", "code"),
            " y ",
            ("BottomNavState", "code"),
            " para centralizar los destinos y las reglas de actualización de notificaciones."
        ],
    )
    add_numbered_item(
        doc,
        2,
        "Construir el contenedor principal Material 3:",
        [
            "Integrar ",
            ("Scaffold", "code"),
            ", ",
            ("CenterAlignedTopAppBar", "code"),
            ", ",
            ("NavigationBar", "code"),
            ", ",
            ("NavigationBarItem", "code"),
            ", ",
            ("BadgedBox", "code"),
            " y transiciones ",
            ("Crossfade", "code"),
            " siguiendo las buenas prácticas del recurso base (Easy Tuto, 2024)."
        ],
    )
    add_numbered_item(
        doc,
        3,
        "Desarrollar pantallas destino interactivas:",
        [
            "Implementar ",
            ("HomePage", "code"),
            ", ",
            ("NotificationPage", "code"),
            " y ",
            ("SettingsPage", "code"),
            " con identidad visual de la Universidad Politécnica de Pachuca (UPP), control "
            "reactivo del contador de insignias y tema claro/oscuro dinámico."
        ],
    )
    add_numbered_item(
        doc,
        4,
        "Validar y publicar la solución:",
        [
            "Ejecutar pruebas unitarias con JUnit 4, comprobar la compilación del APK en Gradle, "
            "capturar evidencia real en el emulador Android API 37 y subir el proyecto completo "
            "junto con el reporte a GitHub."
        ],
    )

    add_h2(doc, "1.4 Justificación y marco conceptual")
    add_body_para(
        doc,
        [
            "Dominar la navegación inferior declarativa en Jetpack Compose es indispensable en el "
            "perfil de un ingeniero en Tecnologías de la Información e Innovación Digital, ya que "
            "constituye el estándar actual promovido por Google para interfaces Android. La "
            "Tabla 1 sintetiza las diferencias técnicas clave entre el enfoque tradicional basado "
            "en vistas XML y la arquitectura declarativa de Material Design 3 adoptada en esta "
            "práctica."
        ],
    )

    add_styled_table(
        doc,
        title="Comparativa técnica entre navegación inferior imperativa (XML) y declarativa (Jetpack Compose Material 3)",
        headers=[
            "Dimensión técnica",
            "Sistema de Vistas XML (BottomNavigationView)",
            "Jetpack Compose Material 3 (NavigationBar)",
        ],
        rows=[
            [
                ("Definición de destinos", "bold"),
                ["Archivo estático ", ("res/menu/bottom_menu.xml", "code"), " separado del código Kotlin."],
                ["Lista tipada ", ("List<NavItem>", "code"), " en Kotlin iterada con ", ("forEachIndexed", "code"), "."],
            ],
            [
                ("Contenedor estructural", "bold"),
                ["Layouts anidados (", ("ConstraintLayout", "code"), " + ", ("FrameLayout", "code"), ")."],
                [("Scaffold", "code"), " con ranuras ", ("topBar", "code"), ", ", ("bottomBar", "code"), " e ", ("innerPadding", "code"), " automático."],
            ],
            [
                ("Insignias (Badges)", "bold"),
                ["API imperativa ", ("getOrCreateBadge(id)", "code"), " con gestión manual de visibilidad."],
                ["Composición condicional con ", ("BadgedBox", "code"), " y ", ("Badge", "code"), " ligada al estado."],
            ],
            [
                ("Cambio de pantalla", "bold"),
                ["Transacciones de ", ("FragmentManager", "code"), " o ", ("NavController", "code"), " XML."],
                ["Expresión ", ("when (selectedIndex)", "code"), " envuelta en ", ("Crossfade", "code"), " declarativo."],
            ],
            [
                ("Persistencia ante rotación", "bold"),
                ["Serialización manual en ", ("onSaveInstanceState(Bundle)", "code"), "."],
                ["Automática mediante ", ("rememberSaveable", "code"), " y estado elevado."],
            ],
            [
                ("Pruebas de lógica", "bold"),
                ["Acoplada al ciclo de vida de ", ("Activity", "code"), " y ", ("Fragment", "code"), "."],
                ["Estado puro en ", ("BottomNavState", "code"), " verificable directamente con JUnit 4."],
            ],
        ],
        col_widths_in=[1.55, 2.45, 2.50],
    )

    # =========================================================================
    # 2. DESARROLLO
    # =========================================================================
    add_h1(doc, "2. Desarrollo", page_break=True)

    add_h2(doc, "2.1 Preparación del entorno y estructura del proyecto en Android Studio")
    add_body_para(
        doc,
        [
            "El proyecto fue creado con el nombre ",
            ("BottomNavigationCompose", "code"),
            " bajo el paquete institucional ",
            ("com.upp.bottomnavigationcompose", "code"),
            ", empleando Kotlin 2.2.10, Android Gradle Plugin (AGP) 9.5.1, Gradle Wrapper 9.6.0 "
            "y el catálogo de versiones ",
            ("gradle/libs.versions.toml", "code"),
            " con Jetpack Compose BOM ",
            ("2026.02.01", "code"),
            ". Se configuró ",
            ("minSdk = 24", "code"),
            ", ",
            ("compileSdk = 36", "code"),
            " y ",
            ("targetSdk = 36", "code"),
            ", habilitando ",
            ("buildFeatures { compose = true }", "code"),
            " e incorporando ",
            ("material-icons-extended", "code"),
            " para disponer de íconos rellenos (",
            ("Filled", "code"),
            ") y contorneados (",
            ("Outlined", "code"),
            ") que distinguen visualmente el destino seleccionado."
        ],
    )
    add_body_para(
        doc,
        [
            "Como se ilustra en la Figura 1, la arquitectura declarativa se organiza alrededor de "
            "un contenedor ",
            ("Scaffold", "code"),
            " que coordina tres regiones: una barra superior centrada (",
            ("CenterAlignedTopAppBar", "code"),
            "), un conmutador de pantallas animado (",
            ("ContentScreen", "code"),
            " con ",
            ("Crossfade", "code"),
            ") que respeta ",
            ("innerPadding", "code"),
            ", y una barra inferior ",
            ("NavigationBar", "code"),
            " con tres elementos (",
            ("Inicio", "italic"),
            ", ",
            ("Notificaciones", "italic"),
            " y ",
            ("Ajustes", "italic"),
            ")."
        ],
    )

    add_figure(
        doc,
        assets_dir / "fig_1_bottom_nav_architecture.png",
        title="Arquitectura declarativa de la barra de navegación inferior (Scaffold, NavigationBar, BadgedBox y ContentScreen) en Jetpack Compose Material 3.",
        width_in=6.35,
        border_hex="B8A6AE",
    )

    add_body_para(
        doc,
        [
            "Para mantener un código limpio, escalable y fácil de mantener en Android Studio, se "
            "separaron las responsabilidades en paquetes especializados: ",
            ("model", "code"),
            " para los modelos inmutables y transiciones de estado, ",
            ("ui", "code"),
            " para el ensamblado del ",
            ("Scaffold", "code"),
            ", ",
            ("ui.pages", "code"),
            " para cada destino de navegación y ",
            ("ui.theme", "code"),
            " para la identidad cromática guinda/dorado de la UPP. La Tabla 2 resume la "
            "especificación de los componentes Material Design 3 utilizados, mientras que la Tabla 3 "
            "detalla la organización de archivos del proyecto."
        ],
    )

    add_styled_table(
        doc,
        title="Componentes de Material Design 3 y propiedades aplicadas en la barra de navegación inferior",
        headers=["Componente Compose", "Propiedades clave configuradas", "Función dentro de la aplicación"],
        rows=[
            [
                ("Scaffold", "code"),
                [("topBar", "code"), ", ", ("bottomBar", "code"), ", ", ("innerPadding", "code")],
                "Orquesta la estructura visual estándar de Material 3 evitando solapamientos con la barra inferior y las barras del sistema.",
            ],
            [
                ("CenterAlignedTopAppBar", "code"),
                [("title", "code"), ", ", ("TopAppBarDefaults.topAppBarColors", "code")],
                "Muestra el encabezado institucional dinámico (UPP · Inicio / Notificaciones / Ajustes) con color primario guinda.",
            ],
            [
                ("NavigationBar", "code"),
                ["Bloque ", ("navItemList.forEachIndexed", "code")],
                "Contenedor inferior Material 3 que distribuye equitativamente los destinos de nivel superior.",
            ],
            [
                ("NavigationBarItem", "code"),
                [("selected", "code"), ", ", ("onClick", "code"), ", ", ("icon", "code"), ", ", ("label", "code"), ", ", ("alwaysShowLabel", "code")],
                "Representa cada destino con indicador en píldora, cambio entre ícono Outlined/Filled y soporte de accesibilidad.",
            ],
            [
                ("BadgedBox / Badge", "code"),
                ["Condicional ", ("if (navItem.badgeCount > 0)", "code")],
                "Superpone el contador dinámico de alertas sin leer sobre el ícono de Notificaciones y se oculta automáticamente al llegar a cero.",
            ],
            [
                ("Crossfade", "code"),
                [("targetState = uiState.selectedIndex", "code"), ", ", ("tween(220)", "code")],
                "Aplica una transición suave de opacidad al alternar entre HomePage, NotificationPage y SettingsPage.",
            ],
        ],
        col_widths_in=[1.65, 2.05, 2.80],
    )

    add_styled_table(
        doc,
        title="Estructura modular y responsabilidades de los archivos Kotlin del proyecto BottomNavigationCompose",
        headers=["Archivo fuente", "Capa / Paquete", "Responsabilidad principal"],
        rows=[
            [
                ("MainActivity.kt", "code"),
                ("com.upp.bottomnavigationcompose", "code"),
                ["Habilita ", ("enableEdgeToEdge()", "code"), ", conserva estado con ", ("rememberSaveable", "code"), " y aplica el tema UPP."],
            ],
            [
                ("NavItem.kt", "code"),
                ("model", "code"),
                ["Define ", ("NavItem", "code"), ", ", ("NotificationMessage", "code"), " y ", ("BottomNavState", "code"), " con métodos puros de transición."],
            ],
            [
                ("MainScreen.kt", "code"),
                ("ui", "code"),
                ["Implementa ", ("MainScreen", "code"), " (", ("Scaffold", "code"), " + ", ("NavigationBar", "code"), "), ", ("ContentScreen", "code"), " y tres vistas ", ("@Preview", "code"), "."],
            ],
            [
                ("HomePage.kt", "code"),
                ("ui.pages", "code"),
                "Renderiza la tarjeta institucional UPP con escudo oficial, métricas en tiempo real y accesos directos elevados.",
            ],
            [
                ("NotificationPage.kt", "code"),
                ("ui.pages", "code"),
                ["Presenta la ", ("LazyColumn", "code"), " de alertas interactivas que actualizan en vivo el contador ", ("Badge", "code"), "."],
            ],
            [
                ("SettingsPage.kt", "code"),
                ("ui.pages", "code"),
                ["Ofrece controles ", ("Switch", "code"), " para modo oscuro, visibilidad de insignias y ", ("alwaysShowLabel", "code"), ", más ficha académica."],
            ],
            [
                ("Color.kt / Theme.kt / Type.kt", "code"),
                ("ui.theme", "code"),
                "Configura esquemas claro y oscuro basados en guinda UPP (#6A1B3D), dorado (#9C7228) y tipografía Material 3.",
            ],
            [
                ("NavigationStateTest.kt", "code"),
                ("test (JUnit 4)", "code"),
                "Valida los 7 casos de prueba sobre límites de índice, lectura de alertas, insignias y restauración de estado.",
            ],
        ],
        col_widths_in=[1.85, 1.55, 3.10],
    )

    add_h2(doc, "2.2 Modelado de datos y flujo unidireccional de estado (NavItem y BottomNavState)")
    add_body_para(
        doc,
        [
            "Siguiendo el patrón de ",
            ("Flujo Unidireccional de Datos (UDF)", "bold"),
            " y ",
            ("Elevación de Estado (State Hoisting)", "bold"),
            " ilustrado en la Figura 2, ninguna pantalla hija muta directamente la pestaña activa ni "
            "la lista de notificaciones. En su lugar, ",
            ("BottomNavigationApp", "code"),
            " (en ",
            ("MainActivity.kt", "code"),
            ") actúa como fuente única de verdad utilizando ",
            ("rememberSaveable", "code"),
            " para los valores primitivos (",
            ("selectedIndex", "code"),
            ", ",
            ("darkModeEnabled", "code"),
            ", ",
            ("showBadges", "code"),
            " y ",
            ("alwaysShowLabels", "code"),
            "), construye una instantánea inmutable ",
            ("BottomNavState", "code"),
            " y la pasa hacia abajo a ",
            ("MainScreen", "code"),
            ", mientras los eventos de interacción regresan hacia arriba mediante funciones lambda."
        ],
    )

    add_figure(
        doc,
        assets_dir / "fig_2_udf_state_flow.png",
        title="Flujo unidireccional de datos (UDF) y elevación de estado entre BottomNavigationApp, BottomNavState y las pantallas destino.",
        width_in=6.35,
        border_hex="B8A6AE",
    )

    add_code_block(
        doc,
        "Listado 1. Modelos NavItem y BottomNavState en app/src/main/java/com/upp/bottomnavigationcompose/model/NavItem.kt",
        """data class NavItem(
    val label: String,
    val selectedIcon: ImageVector,
    val unselectedIcon: ImageVector,
    val badgeCount: Int = 0
)

data class BottomNavState(
    val selectedIndex: Int = 0,
    val notifications: List<NotificationMessage> = defaultNotifications(),
    val darkModeEnabled: Boolean = false,
    val showBadges: Boolean = true,
    val alwaysShowLabels: Boolean = true
) {
    val unreadCount: Int
        get() = notifications.count { !it.isRead }

    val effectiveBadgeCount: Int
        get() = if (showBadges) unreadCount else 0

    fun selectTab(index: Int, tabCount: Int = 3): BottomNavState =
        copy(selectedIndex = index.coerceIn(0, (tabCount - 1).coerceAtLeast(0)))

    fun markAsRead(notificationId: Int): BottomNavState = copy(
        notifications = notifications.map { item ->
            if (item.id == notificationId) item.copy(isRead = true) else item
        }
    )
}""",
        font_pt=8.2,
    )

    add_h2(doc, "2.3 Implementación de Scaffold, NavigationBar y BadgedBox (MainScreen)")
    add_body_para(
        doc,
        [
            "En ",
            ("MainScreen.kt", "code"),
            " se declara la lista ",
            ("navItemList", "code"),
            " con los tres destinos primarios de la aplicación: ",
            ("Inicio", "italic"),
            " (índice 0), ",
            ("Notificaciones", "italic"),
            " (índice 1, enlazado a ",
            ("uiState.effectiveBadgeCount", "code"),
            ") y ",
            ("Ajustes", "italic"),
            " (índice 2). Dentro de la ranura ",
            ("bottomBar", "code"),
            " del ",
            ("Scaffold", "code"),
            ", cada ",
            ("NavigationBarItem", "code"),
            " envuelve su ",
            ("Icon", "code"),
            " en un ",
            ("BadgedBox", "code"),
            " que únicamente compone ",
            ("Badge { Text(navItem.badgeCount.toString()) }", "code"),
            " cuando el contador es estrictamente mayor que cero, replicando y ampliando el "
            "comportamiento enseñado en el recurso de referencia (Easy Tuto, 2024). Además, se "
            "agregó el intercambio dinámico entre íconos ",
            ("Icons.Filled", "code"),
            " y ",
            ("Icons.Outlined", "code"),
            " según el estado ",
            ("isSelected", "code"),
            "."
        ],
    )

    add_code_block(
        doc,
        "Listado 2. Barra de navegación inferior Material 3 con BadgedBox en ui/MainScreen.kt",
        """Scaffold(
    modifier = modifier.fillMaxSize(),
    topBar = {
        CenterAlignedTopAppBar(
            title = { Text(text = "UPP · $currentTitle") },
            colors = TopAppBarDefaults.topAppBarColors(
                containerColor = MaterialTheme.colorScheme.primary,
                titleContentColor = MaterialTheme.colorScheme.onPrimary
            )
        )
    },
    bottomBar = {
        NavigationBar {
            navItemList.forEachIndexed { index, navItem ->
                val isSelected = uiState.selectedIndex == index
                NavigationBarItem(
                    selected = isSelected,
                    onClick = { onSelectTab(index) },
                    alwaysShowLabel = uiState.alwaysShowLabels,
                    icon = {
                        BadgedBox(
                            badge = {
                                if (navItem.badgeCount > 0) {
                                    Badge { Text(text = navItem.badgeCount.toString()) }
                                }
                            }
                        ) {
                            Icon(
                                imageVector = if (isSelected) navItem.selectedIcon
                                              else navItem.unselectedIcon,
                                contentDescription = navItem.label
                            )
                        }
                    },
                    label = { Text(text = navItem.label) }
                )
            }
        }
    }
) { innerPadding ->
    ContentScreen(modifier = Modifier.padding(innerPadding), uiState = uiState, ...)
}""",
        font_pt=8.0,
    )

    add_h2(doc, "2.4 Pantallas destino: HomePage, NotificationPage y SettingsPage")
    add_body_para(
        doc,
        [
            "Para enriquecer el valor práctico de la aplicación más allá de etiquetas estáticas, "
            "cada pantalla destino demuestra una faceta concreta de Jetpack Compose sincronizada "
            "con la barra inferior:"
        ],
    )
    add_numbered_item(
        doc,
        1,
        "HomePage (índice 0):",
        [
            "Presenta el encabezado institucional con el escudo oficial de la UPP (",
            ("R.drawable.logo_upp", "code"),
            "), tres tarjetas métricas reactivas (Destinos, Sin leer y Tema activo) y botones de "
            "acceso directo que invocan ",
            ("onSelectTab(1)", "code"),
            " y ",
            ("onSelectTab(2)", "code"),
            ", comprobando que la navegación programática mantiene sincronizada la barra inferior."
        ],
    )
    add_numbered_item(
        doc,
        2,
        "NotificationPage (índice 1):",
        [
            "Despliega en una ",
            ("LazyColumn", "code"),
            " cinco alertas académicas iniciales (igualando el contador inicial de 5 del video base). "
            "Al pulsar cualquier tarjeta no leída, su estilo cambia visualmente y el contador ",
            ("Badge", "code"),
            " de la barra inferior disminuye en tiempo real. También incorpora botones para marcar "
            "todas como leídas (ocultando el ",
            ("Badge", "code"),
            "), generar alertas de prueba (+ Alerta) y restaurar la lista inicial."
        ],
    )
    add_numbered_item(
        doc,
        3,
        "SettingsPage (índice 2):",
        [
            "Integra tres interruptores ",
            ("Switch", "code"),
            " que modifican instantáneamente el estado global: alternancia entre tema claro y modo "
            "oscuro Material 3, activación/ocultamiento de la insignia ",
            ("BadgedBox", "code"),
            " y control de la propiedad ",
            ("alwaysShowLabel", "code"),
            " en cada ",
            ("NavigationBarItem", "code"),
            ", acompañados de la ficha académica de la práctica."
        ],
    )

    add_h2(doc, "2.5 Pruebas unitarias y verificación funcional en emulador Android API 37")
    add_body_para(
        doc,
        [
            "La verificación se ejecutó en dos niveles complementarios. En primer lugar, se corrió "
            "la suite de pruebas unitarias locales (",
            ("NavigationStateTest.kt", "code"),
            ") junto con el ensamblado completo del APK de depuración mediante el comando ",
            (".\\gradlew.bat testDebugUnitTest assembleDebug --no-daemon", "code"),
            ", obteniendo ",
            ("BUILD SUCCESSFUL", "bold"),
            " sin advertencias de compilación ni APIs obsoletas, un artefacto ",
            ("app-debug.apk", "code"),
            " de 18.1 MB y 7 de 7 pruebas aprobadas en 0.049 segundos. En segundo lugar, se "
            "instaló y ejecutó la aplicación en el emulador ",
            ("Medium_Phone_API_37.0", "code"),
            " mediante ",
            ("adb", "code"),
            " para capturar evidencia real de cada estado de navegación."
        ],
    )

    add_styled_table(
        doc,
        title="Matriz de resultados de pruebas unitarias (JUnit 4) y pruebas funcionales en emulador Android API 37",
        headers=["ID", "Caso de prueba / Escenario verificado", "Tipo", "Resultado"],
        rows=[
            ["UT-01", ["Estado inicial: ", ("selectedIndex == 0", "code"), " y 5 notificaciones sin leer (", ("effectiveBadgeCount == 5", "code"), ")."], "Unitaria (JUnit 4)", ("APROBADA", "bold")],
            ["UT-02", ["Límites de índice en ", ("selectTab()", "code"), ": acepta 0..2 y acota valores fuera de rango (-3 -> 0, 99 -> 2)."], "Unitaria (JUnit 4)", ("APROBADA", "bold")],
            ["UT-03", ["Lectura individual e idempotencia: ", ("markAsRead(1)", "code"), " decrementa el contador de 5 a 4 sin doble descuento."], "Unitaria (JUnit 4)", ("APROBADA", "bold")],
            ["UT-04", ["Lectura masiva: ", ("markAllAsRead()", "code"), " lleva el contador de insignias a 0 (ocultando el Badge)."], "Unitaria (JUnit 4)", ("APROBADA", "bold")],
            ["UT-05", ["Ocultamiento por preferencia: ", ("showBadges = false", "code"), " oculta la insignia conservando el conteo interno."], "Unitaria (JUnit 4)", ("APROBADA", "bold")],
            ["UT-06", ["Alta dinámica: ", ("addSampleNotification()", "code"), " incrementa el contador a 6 e inserta al inicio."], "Unitaria (JUnit 4)", ("APROBADA", "bold")],
            ["UT-07", ["Restauración: ", ("resetNotifications()", "code"), " restablece las 5 alertas iniciales desde estado vacío."], "Unitaria (JUnit 4)", ("APROBADA", "bold")],
            ["UI-01", "Arranque en frío en emulador API 37 y renderizado de HomePage con Badge = 5 y escudo UPP.", "Funcional (Emulador)", ("VERIFICADA", "bold")],
            ["UI-02", "Navegación táctil a Notificaciones, lectura de alertas y actualización inmediata del Badge (5 -> 3).", "Funcional (Emulador)", ("VERIFICADA", "bold")],
            ["UI-03", "Navegación táctil a Ajustes y activación de Modo Oscuro dinámico sobre todo el Scaffold.", "Funcional (Emulador)", ("VERIFICADA", "bold")],
        ],
        col_widths_in=[0.65, 3.50, 1.25, 1.10],
    )

    add_body_para(
        doc,
        [
            "Las Figuras 3 a 6 muestran las capturas obtenidas directamente desde el emulador "
            "Android ",
            ("Medium_Phone_API_37.0", "code"),
            " tras instalar el APK compilado. En la Figura 3 se aprecia la pantalla de Inicio con "
            "la barra inferior Material 3 activa y el indicador de 5 notificaciones pendientes. La "
            "Figura 4 exhibe el centro de notificaciones al seleccionar la pestaña intermedia, "
            "mientras que la Figura 5 evidencia la recomposición inmediata del ",
            ("Badge", "code"),
            " al disminuir de 5 a 3 tras marcar dos tarjetas como leídas. Finalmente, la Figura 6 "
            "documenta la pantalla de Ajustes con el modo oscuro activado en tiempo real."
        ],
    )

    add_figure(
        doc,
        assets_dir / "ss_1_home_light.png",
        title="Pantalla de Inicio (HomePage) en emulador Android API 37 mostrando la barra de navegación inferior Material 3 y el Badge inicial en 5.",
        height_in=4.35,
        border_hex="B8A6AE",
    )

    add_figure(
        doc,
        assets_dir / "ss_2_notifications_badge5.png",
        title="Pantalla de Notificaciones (NotificationPage) con las cinco alertas académicas iniciales sincronizadas con BadgedBox.",
        height_in=4.35,
        border_hex="B8A6AE",
    )

    add_figure(
        doc,
        assets_dir / "ss_3_notifications_updated.png",
        title="Actualización reactiva del contador Badge (de 5 a 3) tras marcar dos notificaciones como leídas en NotificationPage.",
        height_in=4.35,
        border_hex="B8A6AE",
    )

    add_figure(
        doc,
        assets_dir / "ss_4_settings_dark.png",
        title="Pantalla de Ajustes (SettingsPage) con modo oscuro Material 3 activo, controles de barra inferior y ficha académica UPP.",
        height_in=4.35,
        border_hex="B8A6AE",
    )

    add_h2(doc, "2.6 Publicación y control de versiones en GitHub")
    add_body_para(
        doc,
        [
            "Una vez verificada la compilación limpia en Gradle, la aprobación de las pruebas "
            "unitarias y la ejecución en emulador, se inicializó el repositorio Git local con un "
            "archivo ",
            (".gitignore", "code"),
            " adecuado para proyectos Android Studio (excluyendo artefactos ",
            (".gradle", "code"),
            ", ",
            ("build/", "code"),
            " y ",
            ("local.properties", "code"),
            "). El código fuente completo, las pruebas, el archivo ",
            ("README.md", "code"),
            " y el reporte técnico en PDF (",
            ("Aaron_Dahir_Lorenzana_Hernandez.pdf", "code"),
            ") fueron publicados en el repositorio ",
            ("https://github.com/ghostdahir1/BottomNavigationCompose", "code"),
            " para su trazabilidad y evaluación docente."
        ],
    )

    # =========================================================================
    # 3. CONCLUSIÓN
    # =========================================================================
    add_h1(doc, "3. Conclusión", page_break=True)

    add_h2(doc, "3.1 Aportes y aprendizajes")
    add_body_para(
        doc,
        [
            "La realización de la Práctica Ocho permitió consolidar el uso de ",
            ("NavigationBar", "code"),
            ", ",
            ("NavigationBarItem", "code"),
            ", ",
            ("Scaffold", "code"),
            " y ",
            ("BadgedBox", "code"),
            " en Jetpack Compose Material Design 3. Se comprobó en la práctica cómo la combinación "
            "de modelos inmutables (",
            ("NavItem", "code"),
            " y ",
            ("BottomNavState", "code"),
            "), flujo unidireccional de datos y ",
            ("rememberSaveable", "code"),
            " simplifica drásticamente la sincronización entre la interfaz y las acciones del "
            "usuario, logrando que tanto la selección de pestañas como los contadores de insignias "
            "y el cambio de tema operen de forma predecible y sin código repetitivo."
        ],
    )

    add_h2(doc, "3.2 Limitaciones identificadas")
    add_body_para(
        doc,
        [
            "La conmutación basada en índice (",
            ("selectedIndex", "code"),
            " + ",
            ("when", "code"),
            ") resulta idónea y ligera para aplicaciones con tres a cinco destinos de primer nivel "
            "sin pilas profundas de subpantallas; sin embargo, cuando se requieren rutas anidadas, "
            "argumentos tipados por URL o enlaces profundos (",
            ("Deep Links", "italic"),
            "), conviene escalar hacia ",
            ("Navigation Compose", "code"),
            " (",
            ("NavHost", "code"),
            " + ",
            ("NavController", "code"),
            "). Asimismo, las notificaciones actuales residen en memoria de sesión y no utilizan "
            "una base de datos local persistente."
        ],
    )

    add_h2(doc, "3.3 Recomendaciones y proyecciones")
    add_body_para(
        doc,
        [
            "Como evolución natural del proyecto se recomienda integrar ",
            ("ViewModel", "code"),
            " con ",
            ("StateFlow", "code"),
            " y persistencia mediante ",
            ("DataStore", "code"),
            " o ",
            ("Room", "code"),
            " para conservar el historial de alertas y preferencias tras el cierre total de la "
            "aplicación, así como incorporar ",
            ("NavigationSuiteScaffold", "code"),
            " de Material 3 Adaptive para transformar automáticamente la barra inferior en un "
            "riel lateral (",
            ("NavigationRail", "code"),
            ") en tabletas y dispositivos plegables."
        ],
    )

    # =========================================================================
    # 4. REFERENCIAS
    # =========================================================================
    add_h1(doc, "4. Referencias", page_break=True)

    _add_apa_ref(
        doc,
        [
            "Android Developers. (2025). ",
            ("Navigation bar — Material Design 3 in Jetpack Compose", "italic"),
            ". Google Developers. https://developer.android.com/develop/ui/compose/components/navigation-bar",
        ],
    )
    _add_apa_ref(
        doc,
        [
            "Android Developers. (2025). ",
            ("Badges in Jetpack Compose (BadgedBox y Badge)", "italic"),
            ". Google Developers. https://developer.android.com/develop/ui/compose/components/badges",
        ],
    )
    _add_apa_ref(
        doc,
        [
            "Android Developers. (2025). ",
            ("Scaffold and Material Components in Jetpack Compose", "italic"),
            ". Google Developers. https://developer.android.com/develop/ui/compose/components/scaffold",
        ],
    )
    _add_apa_ref(
        doc,
        [
            "Android Developers. (2025). ",
            ("State and Jetpack Compose: State hoisting y rememberSaveable", "italic"),
            ". Google Developers. https://developer.android.com/develop/ui/compose/state",
        ],
    )
    _add_apa_ref(
        doc,
        [
            "Easy Tuto. (2024, junio). ",
            ("BottomNavigation Jetpack Compose | Android Studio | 2024", "italic"),
            " [Video]. YouTube. https://www.youtube.com/watch?v=O9csfKW3dZ4",
        ],
    )
    _add_apa_ref(
        doc,
        [
            "Material Design. (2024). ",
            ("Navigation bar — Guidelines & specs (Material Design 3)", "italic"),
            ". Google. https://m3.material.io/components/navigation-bar/overview",
        ],
    )

    # =========================================================================
    # 5. ANEXOS
    # =========================================================================
    add_h1(doc, "5. Anexos", page_break=True)

    add_h2(doc, "Anexo A. Ficha técnica y comandos de compilación del proyecto")
    add_body_para(
        doc,
        [
            "A continuación se documentan los parámetros técnicos de compilación empleados para "
            "reproducir la construcción y validación del proyecto ",
            ("BottomNavigationCompose", "code"),
            " en cualquier estación con Android Studio y JDK 17/21 (JetBrains Runtime incluido):"
        ],
    )
    add_code_block(
        doc,
        "Listado 3. Comandos de compilación, pruebas unitarias y despliegue en emulador",
        """# 1. Definir JetBrains Runtime de Android Studio como JAVA_HOME (Windows PowerShell)
$env:JAVA_HOME = "C:\\Program Files\\Android\\Android Studio\\jbr"

# 2. Ejecutar suite de pruebas unitarias JUnit 4 y ensamblar APK de depuración
.\\gradlew.bat testDebugUnitTest assembleDebug --no-daemon

# 3. Instalar y ejecutar en emulador o dispositivo conectado por ADB
adb install -r app\\build\\outputs\\apk\\debug\\app-debug.apk
adb shell am start -n com.upp.bottomnavigationcompose/.MainActivity

# Repositorio oficial en GitHub:
# https://github.com/ghostdahir1/BottomNavigationCompose""",
        font_pt=8.4,
    )
