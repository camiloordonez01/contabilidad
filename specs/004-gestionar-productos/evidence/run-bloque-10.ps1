param([ValidateSet('E2E', 'Integration', 'Verify', 'UI', 'Regression', 'All')][string]$Area = 'All')
$ErrorActionPreference = 'Stop'
$taxonomyRoot = (Resolve-Path (Join-Path $PSScriptRoot '../../..')).Path
function Invoke-TaxonomyCheck([string]$Executable, [string[]]$Arguments) {
    & $Executable @Arguments
    if ($LASTEXITCODE -ne 0) { throw "Falló la verificación ($LASTEXITCODE): $Executable $($Arguments -join ' ')" }
}
Push-Location $taxonomyRoot
try {
    if ($Area -ne 'Verify') {
        Invoke-TaxonomyCheck 'docker' @('start', 'contabilidad-pricing-b08-test', 'contabilidad-garage-test-1')
        $taxonomyDb = (docker inspect contabilidad-pricing-b08-test | ConvertFrom-Json)[0]
        if ($taxonomyDb.Config.Env -notcontains 'POSTGRES_DB=contabilidad_test') { throw 'Se requiere contabilidad_test.' }
        $taxonomyPassword = ($taxonomyDb.Config.Env | Where-Object { $_.StartsWith('POSTGRES_PASSWORD=') }) -replace '^POSTGRES_PASSWORD=', ''
        $taxonomyPort = $taxonomyDb.HostConfig.PortBindings.'5432/tcp'[0].HostPort
        $env:TEST_DATABASE_URL = 'postgresql://test:' + [Uri]::EscapeDataString($taxonomyPassword) + '@127.0.0.1:' + $taxonomyPort + '/contabilidad_test'
        Set-Location (Join-Path $taxonomyRoot 'backend')
        Invoke-TaxonomyCheck 'node' @('-r', 'ts-node/register', 'tests/setup/garage-bootstrap.ts', 'garage-test')
    }
    Set-Location (Join-Path $taxonomyRoot 'backend')
    $taxonomyJest = @('--experimental-vm-modules', 'node_modules/jest/bin/jest.js', '--runInBand', '--selectProjects')
    if ($Area -in @('Verify', 'All')) { Invoke-TaxonomyCheck 'npm.cmd' @('run', 'verify') }
    if ($Area -in @('Integration', 'All')) { Invoke-TaxonomyCheck 'node' ($taxonomyJest + @('integration', '--runTestsByPath', 'tests/integration/product-taxonomy.integration-spec.ts')) }
    if ($Area -in @('E2E', 'All')) { Invoke-TaxonomyCheck 'node' ($taxonomyJest + @('e2e', '--runTestsByPath', 'tests/e2e/product-taxonomy.e2e-spec.ts')) }
    if ($Area -eq 'Regression') {
        $taxonomyIntegration = @('products', 'product-taxonomy', 'product-search', 'product-images', 'price-lists', 'price-list-schema', 'inventory-write', 'inventory-migrations', 'inventory-access') | ForEach-Object { "tests/integration/$_.integration-spec.ts" }
        Invoke-TaxonomyCheck 'node' ($taxonomyJest + @('integration', '--runTestsByPath') + $taxonomyIntegration)
        $taxonomyHttp = @('products', 'product-taxonomy', 'product-images', 'price-lists') | ForEach-Object { "tests/e2e/$_.e2e-spec.ts" }
        Invoke-TaxonomyCheck 'node' ($taxonomyJest + @('e2e', '--runTestsByPath') + $taxonomyHttp)
    }
    if ($Area -eq 'UI') {
        Set-Location (Join-Path $taxonomyRoot 'frontend')
        Invoke-TaxonomyCheck (Join-Path $env:APPDATA 'npm/pnpm.cmd') @('exec', 'playwright', 'test', '--config=playwright.real.config.ts', 'e2e/product-taxonomy-real.spec.ts', 'e2e/product-gallery-real.spec.ts', '--output=../specs/004-gestionar-productos/evidence/playwright-bloque-10-real')
    }
} finally { Pop-Location }
