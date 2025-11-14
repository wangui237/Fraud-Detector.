# FraudGuard Frontend Startup Script
Write-Host "🚀 Starting FraudGuard Frontend..." -ForegroundColor Green

# Change to frontend directory
Set-Location "frontend"

# Set execution policy for this session only
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force

Write-Host "📦 Installing dependencies..." -ForegroundColor Yellow
try {
    npm install
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Dependencies installed successfully!" -ForegroundColor Green
        Write-Host "🌐 Starting React development server..." -ForegroundColor Blue
        npm start
    } else {
        Write-Host "❌ npm install failed. Please try running as Administrator." -ForegroundColor Red
    }
} catch {
    Write-Host "❌ Error: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "💡 Try running Command Prompt as Administrator instead." -ForegroundColor Yellow
}

Read-Host "Press Enter to continue"

