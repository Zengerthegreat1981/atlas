# Watchdog: run every 30 minutes. Reports whether the translation run is progressing.
# Writes translation-log\STATUS.md and appends to translation-log\watchdog.log
$r   = "C:\Users\zenge\atlas-work"
$log = "$r\translation-log"
$m   = Import-Csv "$log\manifest.csv"
$done    = @($m | Where-Object status -eq 'done').Count
$pending = @($m | Where-Object status -eq 'pending').Count
$skipped = @($m | Where-Object status -eq 'skipped').Count
$stateFile = "$log\.watchdog_state.json"
$prev = $null; if (Test-Path $stateFile) { $prev = Get-Content $stateFile -Raw | ConvertFrom-Json }
$now = Get-Date
if ($null -eq $prev) { $state = 'FIRST CHECK' }
elseif ($pending -eq 0) { $state = 'FINISHED' }
elseif ($done -gt $prev.done) { $state = "RUNNING (+$($done - $prev.done) files since last check)" }
else { $state = 'STALLED (no new files since last check) - restart the worker' }
@{ done = $done; time = $now.ToString('s') } | ConvertTo-Json | Set-Content $stateFile -Encoding utf8
$line = "$($now.ToString('yyyy-MM-dd HH:mm'))  $state  done=$done pending=$pending skipped=$skipped"
Add-Content "$log\watchdog.log" $line -Encoding utf8
Set-Content "$log\STATUS.md" -Encoding utf8 -Value @"
# Translation status
$line

Last check: $($now.ToString('yyyy-MM-dd HH:mm'))
"@
Write-Output $line
