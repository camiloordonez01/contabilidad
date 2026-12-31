param([ValidateSet('Backend', 'UI', 'Real', 'Check', 'Visual')][string]$Area = 'UI')
$ErrorActionPreference = 'Stop'
$pricingRoot = (Resolve-Path (Join-Path $PSScriptRoot '../../..')).Path
$pricingPnpm = Join-Path $env:APPDATA 'npm/pnpm.cmd'
$pricingNodeDirectory = Split-Path (Get-Command node).Source
$env:PATH = "$(Split-Path $pricingPnpm);$pricingNodeDirectory;$env:PATH"
function Invoke-PricingCheck([string]$Executable, [string[]]$Arguments) {
    & $Executable @Arguments
    if ($LASTEXITCODE -ne 0) { throw "Falló la verificación ($LASTEXITCODE): $Executable $($Arguments -join ' ')" }
}
Push-Location $pricingRoot
try {
    if ($Area -in @('Backend', 'Real')) {
        Invoke-PricingCheck 'docker' @('start', 'contabilidad-pricing-b08-test', 'contabilidad-garage-test-1')
        $pricingDb = (docker inspect contabilidad-pricing-b08-test | ConvertFrom-Json)[0]
        if ($pricingDb.Config.Env -notcontains 'POSTGRES_DB=contabilidad_test') { throw 'Se requiere la base aislada contabilidad_test.' }
        $pricingPassword = ($pricingDb.Config.Env | Where-Object { $_.StartsWith('POSTGRES_PASSWORD=') }) -replace '^POSTGRES_PASSWORD=', ''
        $pricingPort = $pricingDb.HostConfig.PortBindings.'5432/tcp'[0].HostPort
        $env:TEST_DATABASE_URL = 'postgresql://test:' + [Uri]::EscapeDataString($pricingPassword) + '@127.0.0.1:' + $pricingPort + '/contabilidad_test'
        Set-Location (Join-Path $pricingRoot 'backend')
        Invoke-PricingCheck 'node' @('-r', 'ts-node/register', 'tests/setup/garage-bootstrap.ts', 'garage-test')
    }
    if ($Area -eq 'Backend') {
        $pricingJest = @('--experimental-vm-modules', 'node_modules/jest/bin/jest.js', '--runInBand', '--selectProjects')
        Invoke-PricingCheck 'node' ($pricingJest + @('unit', '--runTestsByPath', 'src/contexts/inventory/modules/products/domain/resolve-price.spec.ts'))
        Invoke-PricingCheck 'node' ($pricingJest + @('integration', '--runTestsByPath', 'tests/integration/price-lists.integration-spec.ts'))
        Invoke-PricingCheck 'node' ($pricingJest + @('e2e', '--runTestsByPath', 'tests/e2e/price-lists.e2e-spec.ts'))
    } else {
        Set-Location (Join-Path $pricingRoot 'frontend')
        switch ($Area) {
            'UI' {
                $env:E2E_PORT = '5174'
                Invoke-PricingCheck $pricingPnpm @('exec', 'playwright', 'test', 'e2e/product-pricing.spec.ts', 'e2e/product-pricing-ui.spec.ts', '--workers=2', '--output=../specs/004-gestionar-productos/evidence/playwright-bloque-08')
            }
            'Real' { Invoke-PricingCheck $pricingPnpm @('exec', 'playwright', 'test', '--config=playwright.real.config.ts', 'e2e/product-pricing-real.spec.ts', 'e2e/product-gallery-real.spec.ts', 'e2e/products-real.spec.ts', '--output=../specs/004-gestionar-productos/evidence/playwright-bloque-08-real') }
            'Check' { Invoke-PricingCheck $pricingPnpm @('check'); Invoke-PricingCheck $pricingPnpm @('build') }
            'Visual' { Invoke-PricingCheck 'node' @((Join-Path $PSScriptRoot 'build-pricing-review.cjs')) }
        }
    }
} finally { Pop-Location }
