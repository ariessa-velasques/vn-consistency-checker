# Síntese de voz local do Windows (sem enviar o texto a nenhum serviço)
param([string]$Texto, [string]$Saida, [string]$Voz = 'Microsoft Daniel')
$ErrorActionPreference = 'Stop'
[Windows.Media.SpeechSynthesis.SpeechSynthesizer, Windows.Media, ContentType = WindowsRuntime] | Out-Null
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTask = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
$sint = New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
$sint.Voice = [Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices | Where-Object { $_.DisplayName -eq $Voz }
$conteudo = [IO.File]::ReadAllText($Texto, [Text.Encoding]::UTF8)
$tarefa = $asTask.MakeGenericMethod([Windows.Media.SpeechSynthesis.SpeechSynthesisStream]).Invoke($null, @($sint.SynthesizeTextToStreamAsync($conteudo)))
$tarefa.Wait()
$fluxo = [System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($tarefa.Result)
$arquivo = [IO.File]::Create($Saida)
$fluxo.CopyTo($arquivo)
$arquivo.Close()
