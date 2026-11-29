param(
    [string]$EngineDirectory = (Join-Path $env:APPDATA 'pyRevit-Master\bin\netfx\engines\IPY2712PR')
)

$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path $PSScriptRoot -Parent
foreach ($assemblyName in @('pyRevitLabs.Microsoft.Scripting.dll', 'pyRevitLabs.Microsoft.Dynamic.dll', 'pyRevitLabs.IronPython.dll')) {
    [Reflection.Assembly]::LoadFrom((Join-Path $EngineDirectory $assemblyName)) | Out-Null
}
$engine = [IronPython.Hosting.Python]::CreateEngine()
$modules = [Reflection.Assembly]::LoadFrom((Join-Path $EngineDirectory 'pyRevitLabs.IronPython.Modules.dll'))
$engine.Runtime.LoadAssembly($modules)
$scope = $engine.CreateScope()
$scope.SetVariable('project_root', $projectRoot)
$engine.Execute('import sys; sys.dont_write_bytecode = True', $scope) | Out-Null
$sources = Get-ChildItem (Join-Path $projectRoot 'src') -Filter '*.py' -Recurse
foreach ($sourceFile in $sources) {
    $engine.CreateScriptSourceFromFile($sourceFile.FullName).Compile() | Out-Null
}
Write-Output ('Compiled {0} source files with {1}' -f $sources.Count, [IronPython.Hosting.Python].Assembly.GetName().Version)
foreach ($testName in @('test_discovery.py', 'test_rules.py')) {
    $engine = [IronPython.Hosting.Python]::CreateEngine()
    $engine.Runtime.LoadAssembly($modules)
    $testScope = $engine.CreateScope()
    $testScope.SetVariable('project_root', $projectRoot)
    $engine.Execute('import sys; sys.dont_write_bytecode = True', $testScope) | Out-Null
    $engine.ExecuteFile((Join-Path $PSScriptRoot $testName), $testScope) | Out-Null
}
