param([string]$Flavor = 'Espresso')

# A simple pipeline.
$Cups = @('Foam', 'Dirty', 'Espresso')
$Cups | Where-Object { $_ -eq $Flavor } | ForEach-Object {
    Write-Output "Serving $_"
}
