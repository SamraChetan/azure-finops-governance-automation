# Identify unattached Public IPs across India and USA subscriptions to reduce FinOps waste
$unattached = Get-AzPublicIpAddress | Where-Object { $null -eq $_.IpConfiguration }
$unattached | Select-Object Name, ResourceGroupName, Location, IpAddress | Format-Table -AutoSize
