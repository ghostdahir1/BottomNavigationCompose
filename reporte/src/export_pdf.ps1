param(
    [Parameter(Mandatory = $true)][string]$DocxPath,
    [Parameter(Mandatory = $true)][string]$PdfPath
)

$ErrorActionPreference = "Stop"
$absDocx = [System.IO.Path]::GetFullPath($DocxPath)
$absPdf  = [System.IO.Path]::GetFullPath($PdfPath)

if (-not (Test-Path -LiteralPath $absDocx)) {
    throw "Input DOCX not found: $absDocx"
}

$existingPids = @(Get-Process -Name WINWORD -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Id)
$word = $null
$doc  = $null

try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0            # wdAlertsNone
    $word.ScreenUpdating = $false
    $word.AutomationSecurity = 3       # msoAutomationSecurityForceDisable
    $word.Options.UpdateFieldsAtPrint = $true

    $doc = $word.Documents.Open($absDocx, $false, $false, $false)

    # Pass 1: Update body SEQ/fields, headers/footers PAGE, TOC, and Tables of Figures/Tables
    $doc.Fields.Update() | Out-Null
    foreach ($sec in $doc.Sections) {
        foreach ($hdr in $sec.Headers) {
            if ($hdr.Exists) { $hdr.Range.Fields.Update() | Out-Null }
        }
        foreach ($ftr in $sec.Footers) {
            if ($ftr.Exists) { $ftr.Range.Fields.Update() | Out-Null }
        }
    }
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
    foreach ($tof in $doc.TablesOfFigures)  { $tof.Update() }

    $doc.Repaginate()

    # Pass 2: Converge page numbers after TOC/TOF expansion
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
    foreach ($tof in $doc.TablesOfFigures)  { $tof.Update() }

    # Enforce Arial #000000 with no underline (preserves Bold on TOC1, Regular on TOC2/TOF)
    foreach ($toc in $doc.TablesOfContents) {
        $toc.Range.Font.Name = "Arial"
        $toc.Range.Font.Color = 0      # wdColorBlack
        $toc.Range.Font.Underline = 0  # wdUnderlineNone
    }
    foreach ($tof in $doc.TablesOfFigures) {
        $tof.Range.Font.Name = "Arial"
        $tof.Range.Font.Color = 0
        $tof.Range.Font.Underline = 0
    }

    $doc.Repaginate()
    $doc.Save()

    # ExportAsFixedFormat(..., wdExportFormatPDF=17, ..., wdExportCreateHeadingBookmarks=1, ...)
    $doc.ExportAsFixedFormat(
        $absPdf,
        17,     # wdExportFormatPDF
        $false, # OpenAfterExport
        0,      # wdExportOptimizeForPrint
        0,      # wdExportAllDocument
        1,      # From
        1,      # To
        0,      # wdExportDocumentContent
        $true,  # IncludeDocProps
        $true,  # KeepIRM
        1,      # wdExportCreateHeadingBookmarks
        $true,  # DocStructureTags
        $true,  # BitmapMissingFonts
        $false  # UseISO19005_1
    )

    Write-Host ("Exported PDF successfully ({0} pages): {1}" -f $doc.ComputeStatistics(2), $absPdf)
}
finally {
    if ($null -ne $doc) {
        try { $doc.Close(0) } catch {}
        try { [System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null } catch {}
    }
    if ($null -ne $word) {
        try { $word.Quit(0) } catch {}
        try { [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null } catch {}
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()

    # Kill only newly spawned orphaned WINWORD.EXE processes from this run
    Get-Process -Name WINWORD -ErrorAction SilentlyContinue |
        Where-Object { $existingPids -notcontains $_.Id } |
        ForEach-Object { try { Stop-Process -Id $_.Id -Force -ErrorAction SilentlyContinue } catch {} }
}

# Re-assert explicit w:fmt="decimal" on body sectPr pgNumType (Word COM strips default attr on Save)
$pyFix = @'
import zipfile, os, re, sys
p = sys.argv[1]
tmp = p + ".tmp"
with zipfile.ZipFile(p, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "word/document.xml":
            xml = data.decode("utf-8")
            xml = re.sub(r"<w:pgNumType\b(?![^>]*w:fmt=)", '<w:pgNumType w:fmt="decimal"', xml)
            data = xml.encode("utf-8")
        zout.writestr(item, data)
os.replace(tmp, p)
'@
$pyFix | python - $absDocx
