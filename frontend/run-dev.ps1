$ErrorActionPreference = 'Continue'
Set-Location "d:\PHARMA R&D Tool\frontend"
Write-Host "Starting frontend dev server..."
Write-Host "Current directory: $(Get-Location)"
Write-Host "npm version: $(npm --version)"
Write-Host "node version: $(node --version)"
Write-Host ""
Write-Host "Running: npm run dev"
Write-Host "======================================="
npm run dev
