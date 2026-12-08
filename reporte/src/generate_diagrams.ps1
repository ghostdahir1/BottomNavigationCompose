Add-Type -AssemblyName System.Drawing

function New-RoundedPath([float]$x, [float]$y, [float]$w, [float]$h, [float]$r) {
    $path = New-Object System.Drawing.Drawing2D.GraphicsPath
    $d = $r * 2
    $path.AddArc($x, $y, $d, $d, 180, 90)
    $path.AddArc($x + $w - $d, $y, $d, $d, 270, 90)
    $path.AddArc($x + $w - $d, $y + $h - $d, $d, $d, 0, 90)
    $path.AddArc($x, $y + $h - $d, $d, $d, 90, 90)
    $path.CloseFigure()
    return $path
}

function Draw-Box($g, [float]$x, [float]$y, [float]$w, [float]$h, [string]$fillHex, [string]$borderHex, [string]$title, [string]$sub, [string]$titleHex = "#1F1A1C", [float]$titleSize = 15, [float]$subSize = 11.5) {
    $path = New-RoundedPath $x $y $w $h 14
    $brush = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml($fillHex))
    $pen = New-Object System.Drawing.Pen([System.Drawing.ColorTranslator]::FromHtml($borderHex), 2.2)
    $g.FillPath($brush, $path)
    $g.DrawPath($pen, $path)

    $sf = New-Object System.Drawing.StringFormat
    $sf.Alignment = [System.Drawing.StringAlignment]::Center
    $sf.LineAlignment = [System.Drawing.StringAlignment]::Center

    $fTitle = New-Object System.Drawing.Font("Arial", $titleSize, [System.Drawing.FontStyle]::Bold)
    $bTitle = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml($titleHex))

    if ([string]::IsNullOrWhiteSpace($sub)) {
        $rect = [System.Drawing.RectangleF]::new([float]($x + 8), [float]($y + 6), [float]($w - 16), [float]($h - 12))
        $g.DrawString($title, $fTitle, $bTitle, $rect, $sf)
    } else {
        $fSub = New-Object System.Drawing.Font("Arial", $subSize, [System.Drawing.FontStyle]::Regular)
        $bSub = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml("#3A3236"))
        $rectT = [System.Drawing.RectangleF]::new([float]($x + 8), [float]($y + 8), [float]($w - 16), [float]($h * 0.44))
        $rectS = [System.Drawing.RectangleF]::new([float]($x + 10), [float]($y + ($h * 0.44)), [float]($w - 20), [float]($h * 0.50))
        $g.DrawString($title, $fTitle, $bTitle, $rectT, $sf)
        $g.DrawString($sub, $fSub, $bSub, $rectS, $sf)
        $fSub.Dispose(); $bSub.Dispose()
    }
    $path.Dispose(); $brush.Dispose(); $pen.Dispose(); $sf.Dispose(); $fTitle.Dispose(); $bTitle.Dispose()
}

function Draw-Arrow($g, [float]$x1, [float]$y1, [float]$x2, [float]$y2, [string]$colorHex = "#6A1B3D", [string]$label = "") {
    $pen = New-Object System.Drawing.Pen([System.Drawing.ColorTranslator]::FromHtml($colorHex), 2.6)
    $cap = New-Object System.Drawing.Drawing2D.AdjustableArrowCap(6, 7)
    $pen.CustomEndCap = $cap
    $g.DrawLine($pen, $x1, $y1, $x2, $y2)
    if ($label) {
        $f = New-Object System.Drawing.Font("Arial", 10.5, [System.Drawing.FontStyle]::Bold)
        $b = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml($colorHex))
        $sf = New-Object System.Drawing.StringFormat
        $sf.Alignment = [System.Drawing.StringAlignment]::Center
        $mx = ($x1 + $x2) / 2
        $my = ($y1 + $y2) / 2 - 20
        $g.DrawString($label, $f, $b, $mx, $my, $sf)
        $f.Dispose(); $b.Dispose(); $sf.Dispose()
    }
    $cap.Dispose(); $pen.Dispose()
}

$outDir = "C:\Users\ghost\.gemini\antigravity\scratch\BottomNavigationCompose\reporte\assets"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

# =====================================================================
# FIGURA 1: Arquitectura Declarativa Material 3 (Scaffold + NavigationBar)
# =====================================================================
$bmp1 = New-Object System.Drawing.Bitmap(1400, 820)
$g1 = [System.Drawing.Graphics]::FromImage($bmp1)
$g1.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g1.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$g1.Clear([System.Drawing.Color]::White)

# Header banner
Draw-Box $g1 30 24 1340 72 "#6A1B3D" "#4A0F28" "Arquitectura Declarativa de Barra de Navegación Inferior (Jetpack Compose Material 3)" "" "#FFFFFF" 18

# MainActivity container
Draw-Box $g1 50 124 1300 660 "#FAF7F8" "#B8A6AE" "" ""

$fSec = New-Object System.Drawing.Font("Arial", 13.5, [System.Drawing.FontStyle]::Bold)
$bGuinda = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml("#6A1B3D"))
$g1.DrawString("MainActivity -> BottomNavigationComposeTheme -> MainScreen (Scaffold)", $fSec, $bGuinda, 75, 138)

# TopAppBar
Draw-Box $g1 90 182 1220 76 "#FFD9E3" "#6A1B3D" "topBar: CenterAlignedTopAppBar" "Muestra el título contextual dinámico: UPP · Inicio | UPP · Notificaciones | UPP · Ajustes" "#3E001D" 14.5 11.5

# ContentScreen outer box
Draw-Box $g1 90 282 1220 264 "#FFFFFF" "#1E6B7B" "" ""
$bTeal = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml("#1E6B7B"))
$g1.DrawString("content (Modifier.padding(innerPadding)): ContentScreen + Crossfade(targetState = selectedIndex)", $fSec, $bTeal, 114, 296)

# 3 Destination Pages
Draw-Box $g1 124 342 360 176 "#F3EBF0" "#6A1B3D" "when (0) -> HomePage" "Identidad UPP, métricas en vivo`n(destinos, sin leer, tema) y accesos`ndirectos por lambdas elevadas" "#3E001D" 14 11
Draw-Box $g1 520 342 360 176 "#FFF4DF" "#9C7228" "when (1) -> NotificationPage" "LazyColumn con 5 alertas iniciales;`ntocar una tarjeta decrementa el`nBadge; botones Leer todas / + Alerta" "#2D1E00" 14 11
Draw-Box $g1 916 342 360 176 "#E5F5F9" "#1E6B7B" "when (2) -> SettingsPage" "Switches en vivo: Modo Oscuro,`nMostrar insignias (Badge) y`nalwaysShowLabel + ficha UPP" "#0F3D47" 14 11

# Bottom NavigationBar box
Draw-Box $g1 90 578 1220 186 "#F8EFF3" "#6A1B3D" "" ""

Draw-Box $g1 124 598 360 100 "#FFFFFF" "#6A1B3D" "Item 0: Inicio" "Icons.Filled/Outlined.Home`nselected = (selectedIndex == 0)" "#1F1A1C" 13.5 10.8
Draw-Box $g1 520 598 360 100 "#FFFFFF" "#9C7228" "Item 1: Notificaciones [Badge: 5]" "BadgedBox { Badge { Text(count) } }`nIcons.Filled/Outlined.Notifications" "#1F1A1C" 13.5 10.8
Draw-Box $g1 916 598 360 100 "#FFFFFF" "#1E6B7B" "Item 2: Ajustes" "Icons.Filled/Outlined.Settings`nalwaysShowLabel = uiState.alwaysShowLabels" "#1F1A1C" 13.5 10.8

$g1.DrawString("bottomBar: NavigationBar { navItemList.forEachIndexed { index, navItem -> NavigationBarItem(...) } }", $fSec, $bGuinda, 124, 718)

# Arrows connecting bottom items cleanly to destination pages (no overlap with text)
Draw-Arrow $g1 304 598 304 522 "#6A1B3D" ""
Draw-Arrow $g1 700 598 700 522 "#9C7228" ""
Draw-Arrow $g1 1096 598 1096 522 "#1E6B7B" ""

$bmp1.Save("$outDir\fig_1_bottom_nav_architecture.png", [System.Drawing.Imaging.ImageFormat]::Png)
$g1.Dispose(); $bmp1.Dispose()

# =====================================================================
# FIGURA 2: Flujo Unidireccional de Datos (UDF) y State Hoisting
# =====================================================================
$bmp2 = New-Object System.Drawing.Bitmap(1400, 740)
$g2 = [System.Drawing.Graphics]::FromImage($bmp2)
$g2.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g2.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$g2.Clear([System.Drawing.Color]::White)

Draw-Box $g2 30 24 1340 72 "#1E6B7B" "#0F3D47" "Flujo Unidireccional de Datos (UDF) y Elevación de Estado (State Hoisting)" "" "#FFFFFF" 18

# Left: State Holder
Draw-Box $g2 60 150 430 480 "#FAF7F8" "#6A1B3D" "" ""
$g2.DrawString("Fuente Única de Verdad (State Holder)", $fSec, $bGuinda, 105, 168)
Draw-Box $g2 92 214 366 136 "#FFD9E3" "#6A1B3D" "BottomNavigationApp (MainActivity)" "rememberSaveable { mutableIntStateOf(0) }`nrememberSaveable: darkMode, showBadges,`nalwaysShowLabels | remember: notifications" "#3E001D" 13 10.5
Draw-Box $g2 92 380 366 216 "#FFFFFF" "#6A1B3D" "BottomNavState (Inmutable)" "selectTab(index)`nmarkAsRead(id) -> unreadCount--`nmarkAllAsRead() -> unreadCount = 0`naddSampleNotification() -> unreadCount++`nresetNotifications() -> 5 alertas iniciales" "#1F1A1C" 13 10.5

# Right: Stateless UI Composables
Draw-Box $g2 870 150 470 480 "#F4FAFC" "#1E6B7B" "" ""
$g2.DrawString("Componentes Declarativos (Stateless UI)", $fSec, $bTeal, 922, 168)
Draw-Box $g2 902 214 406 116 "#FFFFFF" "#1E6B7B" "MainScreen + NavigationBar" "Recibe uiState: BottomNavState`nRenderiza pestaña activa y BadgedBox" "#1F1A1C" 13 10.5
Draw-Box $g2 902 356 406 116 "#FFFFFF" "#9C7228" "HomePage & NotificationPage" "Muestran métricas y tarjetas interactivas`nEmiten onSelectTab y onMarkAsRead(id)" "#1F1A1C" 13 10.5
Draw-Box $g2 902 498 406 104 "#FFFFFF" "#6A1B3D" "SettingsPage" "Emite onToggleDarkMode, onToggleBadges`ny onToggleAlwaysShowLabels" "#1F1A1C" 13 10.5

# Top Arrow: State Flows Down
Draw-Arrow $g2 496 278 864 278 "#1E6B7B" "Estado fluye hacia abajo (uiState: BottomNavState)"
Draw-Box $g2 544 300 272 72 "#E5F5F9" "#1E6B7B" "Recomposición Automática" "Solo los composables que leen`nel estado mutado se redibujan" "#0F3D47" 12 10

# Bottom Arrow: Events Flow Up
Draw-Arrow $g2 864 510 496 510 "#6A1B3D" "Eventos suben vía Lambdas (() -> Unit)"
Draw-Box $g2 544 532 272 76 "#FFD9E3" "#6A1B3D" "Callbacks Elevados" "onSelectTab(idx), onMarkAsRead(id),`nonMarkAllRead, onToggleDarkMode" "#3E001D" 12 10

# Footer note
Draw-Box $g2 60 656 1280 56 "#F3EBF0" "#B8A6AE" "Ventaja clave: El estado de pestaña y tema sobrevive a rotaciones de pantalla gracias a rememberSaveable y las reglas son 100% verificables con JUnit 4." "" "#3E001D" 11.5

$bmp2.Save("$outDir\fig_2_udf_state_flow.png", [System.Drawing.Imaging.ImageFormat]::Png)
$g2.Dispose(); $bmp2.Dispose()
$fSec.Dispose(); $bGuinda.Dispose(); $bTeal.Dispose()
Write-Output "Generated fig_1 and fig_2 successfully."
