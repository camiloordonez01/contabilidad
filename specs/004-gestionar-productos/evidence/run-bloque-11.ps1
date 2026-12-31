param([ValidateSet('Prepare','Verify','Integration','HTTP','Frontend','Browser','Discovery','Performance','Multipart','Integrated','Inventory','ImportDiagnostic','Deployment','Real')][string]$Area='Prepare',[string]$TestPattern='')
$ErrorActionPreference='Stop'
$env:PATH="$env:APPDATA\npm;C:\Program Files\nodejs;$env:PATH"
$blockRoot=(Resolve-Path (Join-Path $PSScriptRoot '../../..')).Path
function Invoke-BlockCheck([string]$Executable,[string[]]$Arguments) {
    & $Executable @Arguments
    if ($LASTEXITCODE -ne 0) { throw "Falló $Executable ($LASTEXITCODE): $($Arguments -join ' ')" }
}
Push-Location $blockRoot
try {
    Invoke-BlockCheck 'docker' @('start','contabilidad-pricing-b08-test','contabilidad-garage-test-1')
    $blockDb=(docker inspect contabilidad-pricing-b08-test | ConvertFrom-Json)[0]
    if ($blockDb.Config.Env -notcontains 'POSTGRES_DB=contabilidad_test') { throw 'Solo fixture contabilidad_test.' }
    $blockPassword=($blockDb.Config.Env | Where-Object { $_.StartsWith('POSTGRES_PASSWORD=') }) -replace '^POSTGRES_PASSWORD=',''
    $blockPort=$blockDb.HostConfig.PortBindings.'5432/tcp'[0].HostPort
    $env:TEST_DATABASE_URL='postgresql://test:'+ [Uri]::EscapeDataString($blockPassword)+'@127.0.0.1:'+$blockPort+'/contabilidad_test'
    $env:DATABASE_URL=$env:TEST_DATABASE_URL
    $env:MIGRATION_DATABASE_URL=$env:TEST_DATABASE_URL
    $env:APP_ENV='local'
    $env:PRODUCTS_E2E_BASE_URL='http://127.0.0.1:4176'
    # verify runs the complete typecheck; avoid rechecking the project in every fixture child.
    $env:TS_NODE_TRANSPILE_ONLY='true'
    Set-Location (Join-Path $blockRoot 'backend')
    Invoke-BlockCheck 'node' @('-r','ts-node/register','tests/setup/garage-bootstrap.ts','garage-test')
    $blockPnpm=Join-Path $env:APPDATA 'npm/pnpm.cmd'
    switch ($Area) {
        'Prepare' {
            $blockDevelopmentDb='inventory_b11_development_test'
            $blockDatabaseExists=docker exec contabilidad-pricing-b08-test psql -U test -d contabilidad_test -At -c "SELECT 1 FROM pg_database WHERE datname='$blockDevelopmentDb'"
            if ($blockDatabaseExists -ne '1') { Invoke-BlockCheck 'docker' @('exec','contabilidad-pricing-b08-test','createdb','-U','test',$blockDevelopmentDb) }
            $blockDevelopmentUrl=[UriBuilder]$env:TEST_DATABASE_URL
            $blockDevelopmentUrl.Path=$blockDevelopmentDb
            $env:DATABASE_URL=$blockDevelopmentUrl.Uri.AbsoluteUri
            $env:MIGRATION_DATABASE_URL=$env:DATABASE_URL
            Invoke-BlockCheck 'npm.cmd' @('run','migration:run','--','--all')
            Invoke-BlockCheck 'npm.cmd' @('run','openapi:export')
        }
        'Verify' { Invoke-BlockCheck 'npm.cmd' @('run','verify') }
        'Integration' { Invoke-BlockCheck 'npm.cmd' @('run','test:integration') }
        'Inventory' {
            $blockIntegration=@('products','product-taxonomy','product-search','product-images','price-lists','price-list-schema','inventory-write','inventory-migrations','inventory-access','customer-directory') | ForEach-Object { "tests/integration/$_.integration-spec.ts" }
            Invoke-BlockCheck 'node' (@('--experimental-vm-modules','node_modules/jest/bin/jest.js','--selectProjects','integration','--runInBand','--runTestsByPath')+$blockIntegration)
        }
        'Deployment' {
            Invoke-BlockCheck 'node' @('--experimental-vm-modules','node_modules/jest/bin/jest.js','--selectProjects','integration','--runInBand','--runTestsByPath','tests/integration/alignment-deployment.integration-spec.ts','tests/integration/deployment.integration-spec.ts','tests/integration/company-profile-migrations.integration-spec.ts','src/contexts/identity/tests/integration/initial-persistence.integration-spec.ts')
        }
        'ImportDiagnostic' {
            Invoke-BlockCheck 'node' @('--experimental-vm-modules','node_modules/jest/bin/jest.js','--selectProjects','integration','--runInBand','--runTestsByPath','tests/integration/third-parties-performance.integration-spec.ts','--testNamePattern=acknowledges HTTP')
        }
        'HTTP' { Invoke-BlockCheck 'npm.cmd' @('run','test:e2e') }
        'Multipart' { Invoke-BlockCheck 'node' @('--experimental-vm-modules','node_modules/jest/bin/jest.js','--selectProjects','e2e','--runInBand','--runTestsByPath','tests/e2e/product-multipart.e2e-spec.ts') }
        'Performance' {
            Set-Location (Join-Path $blockRoot 'frontend')
            Invoke-BlockCheck $blockPnpm @('exec','playwright','test','--config=playwright.real.config.ts','e2e/product-performance-real.spec.ts','--output=../specs/004-gestionar-productos/evidence/playwright-bloque-11-performance')
        }
        'Integrated' {
            Set-Location (Join-Path $blockRoot 'frontend')
            $blockBrowserArgs=@('exec','playwright','test','--config=playwright.real.config.ts','e2e/products-real.spec.ts','e2e/product-integrated-real.spec.ts','--output=../specs/004-gestionar-productos/evidence/playwright-bloque-11-integrated')
            if ($TestPattern) { $blockBrowserArgs+=@('--grep',$TestPattern) }
            Invoke-BlockCheck $blockPnpm $blockBrowserArgs
        }
        'Frontend' {
            Set-Location (Join-Path $blockRoot 'frontend')
            foreach ($blockCommand in @('check','build','build-storybook')) {
                Invoke-BlockCheck $blockPnpm @($blockCommand)
            }
        }
        'Discovery' {
            Set-Location (Join-Path $blockRoot 'frontend')
            Invoke-BlockCheck $blockPnpm @('test:e2e','--list')
            Invoke-BlockCheck $blockPnpm @('exec','playwright','test','--config=playwright.real.config.ts','--list')
        }
        'Browser' {
            Set-Location (Join-Path $blockRoot 'frontend')
            Invoke-BlockCheck $blockPnpm @('test:e2e','--workers=2','--output=../specs/004-gestionar-productos/evidence/playwright-bloque-11')
            Invoke-BlockCheck $blockPnpm @('exec','playwright','test','--config=playwright.real.config.ts','--output=../specs/004-gestionar-productos/evidence/playwright-bloque-11-real')
        }
        'Real' {
            Set-Location (Join-Path $blockRoot 'frontend')
            Invoke-BlockCheck $blockPnpm @('exec','playwright','test','--config=playwright.real.config.ts','--output=../specs/004-gestionar-productos/evidence/playwright-bloque-11-real-final')
        }
    }
} finally { Pop-Location }
