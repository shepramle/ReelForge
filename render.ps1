param([string]$Folder='input')
Set-Location (Join-Path $PSScriptRoot '08_Новые проекты')
$files = @(Get-ChildItem -LiteralPath $Folder -File | Where-Object Extension -Match '^\.(mp4|mov|mkv|m4v|webm)$')
if (!$files.Count) { Write-Host 'Добавь видео в папку input.'; exit 1 }
$failed=0
foreach ($file in $files) {
  $id=[guid]::NewGuid().ToString('N').Substring(0,10)
  $dest="output/$($file.BaseName)_Minimal_$id.mp4"
  $vf='fps=30,scale=1080:1920:force_original_aspect_ratio=increase:force_divisible_by=2,crop=1080:1920,setsar=1,format=yuv420p'
  $srt=[IO.Path]::ChangeExtension($file.FullName,'srt')
  if(Test-Path -LiteralPath $srt){
    $sub="output/$id.srt"
    Copy-Item -LiteralPath $srt -Destination $sub -ErrorAction Stop
    $vf+=",subtitles=filename='$sub':force_style='FontName=Arial,FontSize=13,Bold=1,Outline=1,Shadow=0,MarginV=58,MarginL=10,MarginR=10'"
  }
  Write-Host $file.Name
  & '..\07_Инструменты\ffmpeg.exe' -hide_banner -loglevel error -stats -n -i $file.FullName -map 0:V:0 -map '0:a:0?' -vf $vf -af 'loudnorm=I=-16:TP=-1.5:LRA=11' -ar 48000 -c:a aac -b:a 160k -c:v libx264 -preset veryfast -crf 19 -movflags +faststart $dest
  if($LASTEXITCODE){$failed++; Write-Warning "Ошибка обработки $($file.Name)"} else {Write-Host "Готово $dest"}
}
exit $failed

