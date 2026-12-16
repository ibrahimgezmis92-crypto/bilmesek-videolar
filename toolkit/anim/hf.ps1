param([string]$Scene, [string]$Cmd = "check", [string]$At = "")
$env:Path = "$env:USERPROFILE\tools\bin;$env:USERPROFILE\tools\git\cmd;$env:USERPROFILE\tools\node22;$env:Path"
$env:HYPERFRAMES_FFMPEG_PATH = "$env:USERPROFILE\tools\bin\ffmpeg.exe"
$env:HYPERFRAMES_FFPROBE_PATH = "$env:USERPROFILE\tools\bin\ffprobe.exe"
$cli = "$env:USERPROFILE\git\bilmesek-videolar\.claude\skills\hyperframes\scripts\plugin-cli.mjs"
Set-Location "$env:USERPROFILE\work\anim\$Scene"
switch ($Cmd) {
  "check"    { node $cli --cli-version 0.10.46 check --json | Out-String | Select-String -Pattern '"(ok|severity|message|code)"' -AllMatches | Select -First 40 | % { $_.Line.Trim() } }
  "snapshot" { node $cli --cli-version 0.10.46 snapshot --at $At 2>&1 | Select -Last 3; Get-ChildItem ".hyperframes\artifacts\snapshots" -Recurse -Filter *.png | Sort LastWriteTime -Desc | Select -First 8 FullName }
  "render"   { node $cli --cli-version 0.10.46 render --quality looks -o out.mp4 2>&1 | Select-String -Pattern 'Render complete|rendered in|error|✗|Fix' | % { $_.Line.Trim() } }
}
