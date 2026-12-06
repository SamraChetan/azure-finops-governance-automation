# Audit Azure Bastion hosts across India and USA VNets
Get-AzBastion | Select-Object Name, ResourceGroupName, Location, Sku | Format-Table -AutoSize
