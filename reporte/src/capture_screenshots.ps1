$ErrorActionPreference = "Continue"
$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
$emu = "$env:LOCALAPPDATA\Android\Sdk\emulator\emulator.exe"
$apk = "C:\Users\ghost\.gemini\antigravity\scratch\BottomNavigationCompose\app\build\outputs\apk\debug\app-debug.apk"
$outDir = "C:\Users\ghost\.gemini\antigravity\scratch\BottomNavigationCompose\reporte\assets"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function Get-NodeCenter([string]$xmlPath, [string]$textSubstring, [int]$minY = 0) {
    [xml]$doc = Get-Content -Raw -Encoding UTF8 $xmlPath
    $nodes = $doc.SelectNodes("//node")
    foreach ($n in $nodes) {
        $txt = $n.GetAttribute("text")
        $desc = $n.GetAttribute("content-desc")
        $b = $n.GetAttribute("bounds")
        if (($txt -like "*$textSubstring*") -or ($desc -like "*$textSubstring*")) {
            if ($b -match '\[(\d+),(\d+)\]\[(\d+),(\d+)\]') {
                $x1 = [int]$Matches[1]; $y1 = [int]$Matches[2]; $x2 = [int]$Matches[3]; $y2 = [int]$Matches[4]
                $cy = [int](($y1 + $y2) / 2)
                if ($cy -ge $minY) {
                    return @([int](($x1 + $x2) / 2), $cy)
                }
            }
        }
    }
    return $null
}

function Get-FirstCheckableCenter([string]$xmlPath) {
    [xml]$doc = Get-Content -Raw -Encoding UTF8 $xmlPath
    $nodes = $doc.SelectNodes("//node[@checkable='true']")
    foreach ($n in $nodes) {
        $b = $n.GetAttribute("bounds")
        if ($b -match '\[(\d+),(\d+)\]\[(\d+),(\d+)\]') {
            return @([int](([int]$Matches[1] + [int]$Matches[3]) / 2), [int](([int]$Matches[2] + [int]$Matches[4]) / 2))
        }
    }
    return $null
}

function Capture-Screen([string]$name) {
    & $adb shell screencap -p /sdcard/cap.png
    & $adb pull /sdcard/cap.png "$outDir\$name" | Out-Null
    $len = (Get-Item "$outDir\$name").Length
    Write-Output "Captured $name ($len bytes)"
}

function Dump-Ui([string]$name) {
    for ($try = 0; $try -lt 5; $try++) {
        $res = & $adb shell uiautomator dump /sdcard/ui.xml 2>&1
        if ($res -match "dumped to") {
            & $adb pull /sdcard/ui.xml "$outDir\$name" | Out-Null
            return $true
        }
        Start-Sleep -Seconds 2
    }
    return $false
}

Write-Output "=== Starting Emulator ==="
$proc = Start-Process -FilePath $emu -ArgumentList "-avd", "Medium_Phone_API_37.0", "-no-window", "-no-audio", "-no-boot-anim", "-no-snapshot-save" -PassThru

$booted = $false
for ($i = 0; $i -lt 75; $i++) {
    Start-Sleep -Seconds 2
    $state = (& $adb shell getprop sys.boot_completed 2>$null)
    if ($state -and $state.Trim() -eq "1") {
        $booted = $true
        break
    }
}
if (-not $booted) {
    Write-Output "ERROR: Emulator boot timeout"
    try { Stop-Process -Id $proc.Id -Force } catch {}
    exit 1
}

Start-Sleep -Seconds 5
& $adb shell wm dismiss-keyguard 2>$null
& $adb install -r $apk
& $adb shell am start -W -n com.upp.bottomnavigationcompose/.MainActivity
Start-Sleep -Seconds 8

$ready = $false
for ($w = 0; $w -lt 10; $w++) {
    if (Dump-Ui "ui_home.xml") {
        $xmlTxt = Get-Content -Raw -Encoding UTF8 "$outDir\ui_home.xml"
        if ($xmlTxt -match "UPP") {
            $ready = $true
            break
        }
    }
    Start-Sleep -Seconds 3
}
Write-Output "UI Ready: $ready"
Start-Sleep -Seconds 2

# 1. Home screenshot
Capture-Screen "ss_1_home_light.png"

# Exact bottom bar tab centers (y >= 2100)
$notifTab = Get-NodeCenter "$outDir\ui_home.xml" "Notificaciones" 2100
if (-not $notifTab) { $notifTab = @(540, 2240) }
$settingsTab = Get-NodeCenter "$outDir\ui_home.xml" "Ajustes" 2100
if (-not $settingsTab) { $settingsTab = @(907, 2240) }
Write-Output "Bottom bar coords: Notificaciones=($($notifTab[0]),$($notifTab[1])), Ajustes=($($settingsTab[0]),$($settingsTab[1]))"

# 2. Tap Notificaciones tab -> capture Badge = 5
& $adb shell input tap $notifTab[0] $notifTab[1]
Start-Sleep -Seconds 3
Dump-Ui "ui_notif.xml" | Out-Null
Capture-Screen "ss_2_notifications_badge5.png"

# 3. Tap first two unread notifications -> Badge 5 -> 3
$n1 = Get-NodeCenter "$outDir\ui_notif.xml" "Practica 8 publicada" 300
$n2 = Get-NodeCenter "$outDir\ui_notif.xml" "Revision de arquitectura" 300
Write-Output "Notif card coords: n1=$($n1 -join ','), n2=$($n2 -join ',')"
if ($n1) { & $adb shell input tap $n1[0] $n1[1]; Start-Sleep -Seconds 2 }
if ($n2) { & $adb shell input tap $n2[0] $n2[1]; Start-Sleep -Seconds 2 }
Capture-Screen "ss_3_notifications_updated.png"

# 4. Tap Ajustes tab -> toggle Modo Oscuro -> capture dark mode!
& $adb shell input tap $settingsTab[0] $settingsTab[1]
Start-Sleep -Seconds 3
Dump-Ui "ui_settings.xml" | Out-Null
$darkSwitch = Get-FirstCheckableCenter "$outDir\ui_settings.xml"
if (-not $darkSwitch) {
    $darkRow = Get-NodeCenter "$outDir\ui_settings.xml" "Modo oscuro" 250
    if ($darkRow) { $darkSwitch = @(930, $darkRow[1]) }
}
Write-Output "Dark switch coords: $($darkSwitch -join ',')"
if ($darkSwitch) {
    & $adb shell input tap $darkSwitch[0] $darkSwitch[1]
    Start-Sleep -Seconds 3
}
Capture-Screen "ss_4_settings_dark.png"

Write-Output "=== Shutting down emulator ==="
& $adb emu kill 2>$null
Start-Sleep -Seconds 2
try { Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue } catch {}
Write-Output "=== Done ==="
