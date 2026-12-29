# Run from a fresh PowerShell at the repository root after quickstart setup.
# Supply TEST_DATABASE_URL and TEST_DB_PASSWORD through the environment.
$ErrorActionPreference = 'Stop'
if (-not $env:TEST_DATABASE_URL) {
    throw 'TEST_DATABASE_URL must reference the isolated database ending in _test.'
}
$taskDatabase = [Uri]$env:TEST_DATABASE_URL
if (-not $taskDatabase.AbsolutePath.EndsWith('_test')) {
    throw 'Refusing to run against a database without the _test suffix.'
}
$env:PATH = "$env:APPDATA\npm;$env:PATH"
$taskRoot = Resolve-Path (Join-Path $PSScriptRoot '../../..')

Push-Location (Join-Path $taskRoot 'backend')
try {
    npm run verify:all
    if ($LASTEXITCODE -ne 0) { throw 'Backend verification failed.' }
} finally {
    Pop-Location
}

# No PostgreSQL/Garage/4176 suite runs concurrently with another such suite.
Push-Location (Join-Path $taskRoot 'frontend')
try {
    pnpm check
    if ($LASTEXITCODE -ne 0) { throw 'Frontend checks failed.' }
    pnpm build
    if ($LASTEXITCODE -ne 0) { throw 'Application build failed.' }
    pnpm build-storybook
    if ($LASTEXITCODE -ne 0) { throw 'Storybook build failed.' }
    $env:RUN_NATIVE_ZOOM = '1'
    pnpm test:e2e --workers=1
    if ($LASTEXITCODE -ne 0) { throw 'Mocked browser suite failed.' }
    pnpm exec playwright test --config playwright.real.config.ts --workers=1
    if ($LASTEXITCODE -ne 0) { throw 'Real browser suite failed.' }
} finally {
    Pop-Location
}

# OpenAPI export is a separate local operation: follow quickstart migration and
# APP_ENV instructions, then run npm run openapi:export from backend.
