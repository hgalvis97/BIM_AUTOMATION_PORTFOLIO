param(
    [string]$EngineDirectory = (Join-Path $env:APPDATA 'pyRevit-Master\bin\netfx\engines\IPY2712PR')
)

$ErrorActionPreference = 'Stop'
$projectPath = Split-Path $PSScriptRoot -Parent
foreach ($assemblyName in @('pyRevitLabs.Microsoft.Scripting.dll', 'pyRevitLabs.Microsoft.Dynamic.dll', 'pyRevitLabs.IronPython.dll')) {
    [Reflection.Assembly]::LoadFrom((Join-Path $EngineDirectory $assemblyName)) | Out-Null
}
$engine = [IronPython.Hosting.Python]::CreateEngine()
$sourceFiles = @(Get-ChildItem (Join-Path $projectPath 'src') -Filter '*.py' -Recurse)
foreach ($sourceFile in $sourceFiles) {
    $engine.CreateScriptSourceFromFile($sourceFile.FullName).Compile() | Out-Null
}
Write-Output ('PASS: {0} runtime sources compiled with IronPython {1}.' -f $sourceFiles.Count, [IronPython.Hosting.Python].Assembly.GetName().Version)
Write-Output 'Syntax only; sources were not executed and Revit UI/API compatibility is NOT_RUN.'
