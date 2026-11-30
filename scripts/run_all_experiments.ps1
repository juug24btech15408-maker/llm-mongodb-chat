$root = Resolve-Path (Join-Path $PSScriptRoot '..')
Set-Location $root
$folders = Get-ChildItem lab -Directory | Where-Object Name -Like 'experiment_*' | Sort-Object Name
foreach ($folder in $folders) {
    $main = Join-Path $folder.FullName 'main.py'
    if (-not (Test-Path $main)) { continue }
    $started = Get-Date
    & .\.venv\Scripts\python.exe $main
    $code = $LASTEXITCODE
    $seconds = [Math]::Round(((Get-Date) - $started).TotalSeconds, 2)
    "{0,-45} exit={1,-3} seconds={2}" -f $folder.Name, $code, $seconds
}
