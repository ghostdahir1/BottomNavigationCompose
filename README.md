# BottomNavigationCompose - Barra de Navegación Inferior con Jetpack Compose (UPP)

Práctica 8 de desarrollo de aplicaciones móviles en **Android Studio** utilizando **Kotlin** y **Jetpack Compose (Material Design 3)**. Implementa una barra de navegación inferior (`NavigationBar` y `NavigationBarItem`) integrada en un contenedor `Scaffold`, con soporte para insignias reactivas (`BadgedBox` + `Badge`), persistencia de estado ante cambios de configuración (`rememberSaveable`), flujo unidireccional de datos (UDF / *State Hoisting*) y tema institucional claro/oscuro de la Universidad Politécnica de Pachuca.

## Datos académicos
- **Institución:** Universidad Politécnica de Pachuca (UPP)
- **Programa Educativo:** Ing. en Tecnologías De La Información Y La Innovación Digital
- **Asignatura:** Desarrollo de aplicaciones móviles
- **Práctica:** Práctica Ocho — Barra de Navegación inferior con Jetpack Compose
- **Alumno:** Lorenzana Hernández Aarón Dahir
- **Matrícula:** 2531126341
- **Grupo:** TIID 4-02
- **Profesor:** MIGUEL ANGEL MONTOYA CERRO

## Arquitectura y archivos principales
- `app/src/main/java/com/upp/bottomnavigationcompose/MainActivity.kt` — Punto de entrada con `enableEdgeToEdge()`, administración de estado persistente (`rememberSaveable`) y tema Material 3.
- `app/src/main/java/com/upp/bottomnavigationcompose/model/NavItem.kt` — Modelos inmutables `NavItem`, `NotificationMessage` y `BottomNavState` con reglas de negocio puras.
- `app/src/main/java/com/upp/bottomnavigationcompose/ui/MainScreen.kt` — `Scaffold` con `CenterAlignedTopAppBar`, `NavigationBar`, `NavigationBarItem`, `BadgedBox`/`Badge`, `Crossfade` y vistas `@Preview`.
- `app/src/main/java/com/upp/bottomnavigationcompose/ui/pages/HomePage.kt` — Pantalla de Inicio con identidad UPP, métricas en vivo y accesos directos.
- `app/src/main/java/com/upp/bottomnavigationcompose/ui/pages/NotificationPage.kt` — Centro de notificaciones interactivo sincronizado en vivo con el contador `Badge`.
- `app/src/main/java/com/upp/bottomnavigationcompose/ui/pages/SettingsPage.kt` — Preferencias en vivo (modo oscuro, visibilidad de insignias y `alwaysShowLabel`) y ficha académica.
- `app/src/test/java/com/upp/bottomnavigationcompose/NavigationStateTest.kt` — Pruebas unitarias JUnit 4 para la lógica de navegación y contador de insignias.
- `Aaron_Dahir_Lorenzana_Hernandez.pdf` — Reporte técnico de la práctica en formato PDF con portada, índices dinámicos (contenido, tablas y figuras), introducción, desarrollo, conclusiones y referencias.

## Compilación y pruebas
```powershell
$env:JAVA_HOME = "C:\Program Files\Android\Android Studio\jbr"
.\gradlew.bat testDebugUnitTest assembleDebug
```
