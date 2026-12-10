$ErrorActionPreference = "Stop"

Add-Type -AssemblyName System.Speech

$Project = Split-Path -Parent $MyInvocation.MyCommand.Path
$Script = Get-Content -Raw -Path (Join-Path $Project "script.json") | ConvertFrom-Json
$TakeDirectory = Join-Path $Project "audio\takes"
New-Item -ItemType Directory -Force -Path $TakeDirectory | Out-Null
$Synthesizer = New-Object System.Speech.Synthesis.SpeechSynthesizer

try {
    foreach ($Take in $Script.takes) {
        $Prompt = New-Object System.Speech.Synthesis.PromptBuilder
        for ($Index = 0; $Index -lt $Take.lines.Count; $Index++) {
            $Prompt.AppendText([string]$Take.lines[$Index].spoken)
            if ($Index -lt $Take.lines.Count - 1) {
                $Prompt.AppendBreak([TimeSpan]::FromMilliseconds(650))
            }
        }

        $Output = Join-Path $TakeDirectory ($Take.take + ".wav")
        $Synthesizer.SetOutputToWaveFile($Output)
        $Synthesizer.Speak($Prompt)
        Write-Output ("Wrote " + $Output)
    }
}
finally {
    $Synthesizer.Dispose()
}
