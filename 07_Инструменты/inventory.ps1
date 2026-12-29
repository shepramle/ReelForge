$ErrorActionPreference='Stop'
$root=(Get-Location).Path
if($root -ne 'C:\Users\sheeple\Documents\Codex\ReelForge'){throw 'root'}
$dirs='01_Готовые ролики','02_Исходники','03_Озвучка','04_Музыка','05_Шаблоны','06_Источники и лицензии','07_Инструменты','08_Новые проекты'
$dirs|ForEach-Object{[IO.Directory]::CreateDirectory((Join-Path $root $_))|Out-Null}
$rows=foreach($d in '.','test','output','Fleck','Fleck/Series','Fleck/Series/Series_01-05','Fleck/Series/EMR_Voice','Fleck/__pycache__','Fleck/Series/__pycache__','Fleck/VoiceTest'){
foreach($file in Get-ChildItem -LiteralPath $d -File){
$n=$file.Name
$to=$null
$group=if($d -like 'Fleck/Series*'){'Серия'}elseif($d -eq 'Fleck'){'Flecktarn'}else{'Орбита'}
if($d -eq '.'){
 if($n -in 'cycle.jpg','final.jpg','review.jpg','strip.jpg'){$to='trash'}
 elseif($n -eq 'lunar.mp4'){$to="$($dirs[1])/Орбита"}
 elseif($n -like 'orbit.*'){$to=if($n -like '*.wav'){$dirs[3]}else{"$($dirs[4])/Орбита"}}
 elseif($n -in 'svs.html','nasa.json'){$to="$($dirs[5])/Орбита"}
 else{continue}
}elseif($d -eq 'test' -or $d -like '*__pycache__'){$to='trash'}
elseif($d -eq 'output'){$to=if($n -eq 'Orbit_Final.mp4'){"$($dirs[0])/Орбита"}elseif($n -in '817583083c.srt','demo_Minimal_817583083c.mp4','Orbit.mp4'){'trash'}else{continue}}
elseif($d -like '*VoiceTest'){if($n -in 'install.log','Compare.mp3'){$to='trash'}else{continue}}
elseif($d -like '*Series_01-05'){$to="$($dirs[0])/Camouflage Files"}
elseif($d -like '*EMR_Voice'){$to='trash'}
elseif($n -eq 'Camouflage_01-05.zip'){$to=$dirs[0]}
elseif($n -in '05_DPM_Final.mp4','05_Credits.txt','Flecktarn_Final.mp4','Flecktarn_EN.mp4','Sources.txt','Credits_EN.txt'){$to=if($n -like '05_*'){"$($dirs[0])/Отдельно/DPM"}else{"$($dirs[0])/Отдельно/Flecktarn"}}
elseif($n -match '^(music-.*|fixed5)\.(dat|wav)$'){
 $to=if($n -match '01618cd2|f518c030|58523cb6|d41e21a2|6432f5b0|cff3354f'){$dirs[3]}elseif($n -match '6d157e8f'){"$($dirs[2])/03_EMR_Эталон"}elseif($n -match '71c1f9cc|8f6ae013|4dbbffed|dfe75a9d|fixed5'){"$($dirs[2])/Диктор"}elseif($n -match '739ab51c|05b2279a|ac33b6fe'){"$($dirs[2])/Другие версии"}else{'trash'}
}
elseif($n -match '^(vb\.mp4|900\.jpg)$'){$to='trash'}
elseif($n -match '^(\d+\.jpg|emblem\.png|army\.mp4|v[2-6]\.mp4)$'){$to="$($dirs[1])/$group"}
elseif($n -match '\.(html|url)$|Credits.txt$'){$to="$($dirs[5])/$group"}
elseif($n -match '\.(py|ass|json)$'){$to="$($dirs[4])/$group"}
elseif($n -match '^(cut\d+|detail\d+|updated4|english_video|0[1-6]_.*|Flecktarn)\.mp4$|^(still\d+|p\d+|check05|logo_check|logo|e)\.png$|^(sheet|frames|shots|encheck|check\d*|brit|proof|v\d-check)\.jpg$|^(transfer|pickup|enpickup|series\d+)\.bin$|^Camouflage_(Files|EMR_Voice).zip$|^(test|emrt|male1|quality|review|audit|check).*\.mp3$|^(dpm_try.wav|cuts2?.txt|b.m3u8|brit.m3u8)$'){$to='trash'}
else{throw $n}
$target=if($to -eq 'trash'){'trash'}else{"$to/$n"}
[pscustomobject]@{Source=$file.FullName.Substring($root.Length+1);Target=$target;Bytes=$file.Length;Hash=(Get-FileHash -LiteralPath $file.FullName).Hash}
}}
$rows|Export-Csv '07_Инструменты/Сортировка.csv' -NoTypeInformation -Encoding utf8BOM
$rows|Where-Object Target -eq trash|Measure-Object Bytes -Sum
$rows|Where-Object Target -ne trash|Group-Object Target|Where-Object Count -gt 1
