$eventData = [Console]::In.ReadToEnd() | ConvertFrom-Json -ErrorAction Stop
$command = $eventData.tool_input.command
$databaseName = '(?<![\w.-])expense_tracker\.db(?![\w.-])'
$deleteCommand = '\b(Remove-Item|Clear-Item|rm|rmdir|ri|rd|del|erase|remove|unlink|delete|shred)\b'

if ($command -is [string] -and $command -match $databaseName -and $command -match $deleteCommand) {
    @{
        hookSpecificOutput = @{
            hookEventName = 'PreToolUse'
            permissionDecision = 'deny'
            permissionDecisionReason = 'Deletion blocked: expense_tracker.db is protected.'
        }
    } | ConvertTo-Json -Depth 3 -Compress
}
