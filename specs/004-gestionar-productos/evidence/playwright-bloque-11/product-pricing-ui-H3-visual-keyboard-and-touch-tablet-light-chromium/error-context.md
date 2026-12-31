# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: product-pricing-ui.spec.ts >> H3 visual keyboard and touch tablet light
- Location: e2e\product-pricing-ui.spec.ts:322:5

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.fill: Test timeout of 30000ms exceeded.
Call log:
  - waiting for getByLabel('Correo electrónico')

```

# Test source

```ts
  359 |               before: null,
  360 |               after: parties[0].identification,
  361 |             },
  362 |             {
  363 |               id: uuid(41),
  364 |               actorId: 'Administrador de prueba',
  365 |               occurredAt: '2026-12-22T16:30:00Z',
  366 |               action: 'replaced',
  367 |               before: parties[0].identification,
  368 |               after: { ...parties[0].identification },
  369 |             },
  370 |           ],
  371 |           page: Number(url.searchParams.get('page') ?? 1),
  372 |           pageSize: 25,
  373 |           total: 2,
  374 |         })
  375 |       const party = parties.find((item) => path.includes('/' + item.id))
  376 |       if (party) {
  377 |         if (method === 'PATCH' || method === 'PUT' || path.endsWith('/status')) {
  378 |           if (state.conflict) {
  379 |             const code = state.conflict === 'version' ? 'stale_version' : 'duplicate_identity'
  380 |             state.conflict = ''
  381 |             return respond(
  382 |               null,
  383 |               409,
  384 |               'third_parties.' + code,
  385 |               'Conflicto',
  386 |               code === 'duplicate_identity'
  387 |                 ? [
  388 |                     {
  389 |                       field: 'identification',
  390 |                       rule: 'duplicateIdentification',
  391 |                       message:
  392 |                         'La identificación pertenece a Tercero sintético existente (deshabilitado).',
  393 |                       thirdPartyId: parties[1].id,
  394 |                       status: 'disabled',
  395 |                     },
  396 |                   ]
  397 |                 : undefined,
  398 |             )
  399 |           }
  400 |           if (state.validation) {
  401 |             state.validation = false
  402 |             return respond(null, 422, 'third_parties.invalid', 'Revisa el correo de contacto.', [
  403 |               { field: 'contactEmail', message: 'El correo no es válido.' },
  404 |             ])
  405 |           }
  406 |           Object.assign(party, request.postDataJSON(), { version: party.version + 1 })
  407 |           return respond(party)
  408 |         }
  409 |         return respond(party)
  410 |       }
  411 |       if (!path.endsWith('/third-parties'))
  412 |         return respond(null, 404, 'third_parties.not_found', 'No se encontró una ficha disponible.')
  413 |       if (method === 'POST') {
  414 |         const input = request.postDataJSON()
  415 |         const created = {
  416 |           ...input,
  417 |           id: uuid(700),
  418 |           version: 1,
  419 |           status: 'active' as const,
  420 |           identification: { ...input.identification, id: uuid(900) },
  421 |         }
  422 |         parties.push(created)
  423 |         return respond(
  424 |           {
  425 |             thirdParty: created,
  426 |             identification: created.identification,
  427 |             classifications: input.classifications.map((classification: string) => ({
  428 |               classification,
  429 |             })),
  430 |           },
  431 |           201,
  432 |         )
  433 |       }
  434 |       if (state.listDelay) await new Promise((resolve) => setTimeout(resolve, state.listDelay))
  435 |       if (state.failList-- > 0)
  436 |         return respond(null, 503, 'http.unavailable', 'No se pudo consultar el directorio.')
  437 |       let filtered = parties.filter(
  438 |         (item) =>
  439 |           (url.searchParams.get('status') ?? 'active') === 'all' ||
  440 |           item.status === (url.searchParams.get('status') ?? 'active'),
  441 |       )
  442 |       const q = url.searchParams.get('q')?.toLowerCase()
  443 |       if (q) filtered = filtered.filter((item) => JSON.stringify(item).toLowerCase().includes(q))
  444 |       const page = Number(url.searchParams.get('page') ?? 1)
  445 |       const pageSize = Number(url.searchParams.get('pageSize') ?? 25)
  446 |       return respond({
  447 |         items: filtered.slice((page - 1) * pageSize, page * pageSize),
  448 |         total: filtered.length,
  449 |         page,
  450 |         pageSize,
  451 |       })
  452 |     },
  453 |   )
  454 |   return state
  455 | }
  456 | 
  457 | export async function signInThirdParties(page: Page) {
  458 |   await page.goto('/third-parties')
> 459 |   await page.getByLabel('Correo electrónico').fill(account.email)
      |                                               ^ Error: locator.fill: Test timeout of 30000ms exceeded.
  460 |   await page.getByLabel('Contraseña', { exact: true }).fill('password123')
  461 |   await page.getByRole('button', { name: 'Ingresar a mi cuenta' }).click()
  462 |   await page.getByRole('heading', { name: 'Directorio de terceros', exact: true }).first().waitFor()
  463 | }
  464 | 
  465 | export async function navigateThirdParties(page: Page, name: string) {
  466 |   if (name === 'Importar') {
  467 |     if (!(await page.getByRole('link', { name, exact: true }).isVisible()))
  468 |       await navigateThirdParties(page, 'Directorio')
  469 |     await page.getByRole('link', { name, exact: true }).click()
  470 |     return
  471 |   }
  472 |   const nav = page.getByRole('navigation', { name: 'Navegación principal' })
  473 |   if (!(await nav.isVisible()))
  474 |     await page.getByRole('button', { name: 'Alternar barra lateral', exact: true }).click()
  475 |   const link = nav.getByRole('link', { name, exact: true })
  476 |   if (!(await link.isVisible())) {
  477 |     await nav.getByRole('button', { name: 'Terceros', exact: true }).click()
  478 |     await page.getByRole('menuitem', { name, exact: true }).or(link).click()
  479 |   } else await link.click()
  480 |   await page.locator('[data-slot="sidebar"][data-mobile="true"]').waitFor({ state: 'hidden' })
  481 | }
  482 | 
```