$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
$v=New-Object -ComObject SAPI.SpVoice
$t=New-Object -ComObject SAPI.SpObjectToken
$t.SetId('HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-ES_HELENA_11.0')
$v.Voice=$t
$v.Rate=1
$scenes=Get-Content guion.json -Raw -Encoding UTF8 | ConvertFrom-Json
New-Item -ItemType Directory -Force toma | Out-Null
foreach($s in $scenes){
 $i=0
 foreach($line in $s[1]){
  $seg=@($line[0],$line[-1])
  for($j=0;$j -lt 2;$j++){
   $f=New-Object -ComObject SAPI.SpFileStream
   $f.Open((Join-Path $PSScriptRoot "toma/$($s[0])-$i-$j.wav"),3,$false)
   $v.AudioOutputStream=$f
   $spoken=$seg[$j].Replace('24 %','veinticuatro por ciento')
   $null=$v.Speak($spoken)
   $f.Close()
  }
  $i++
 }
}
