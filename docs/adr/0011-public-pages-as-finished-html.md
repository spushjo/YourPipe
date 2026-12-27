# ADR-0011: Public pages are finished HTML, made when the interface is built

Status: Proposed

Date: 2026-12-27

## Context

The owner wants public pages that search engines find and that win customers (answer of 27 December 2026, pull request #12). The product itself is one single-page app: its first answer is an empty page, and a script draws the rest. Google renders scripts, later and not always; Yandex, which matters most here, says itself that content should be in the first answer. The public pages also have to load fast on a phone, and must stand when the program is down.

## Decision

- **Each public page is an HTML file that is finished when the interface is built.** The pages are Vue components in `frontend/src/site/`, beside the app and with the same tokens and parts. A script of our own, `frontend/build/site.ts`, renders each with `vue/server-renderer`, writes head, page and links into a file, and makes `sitemap.xml`, `robots.txt` and the page for 404. `vue/server-renderer` belongs to Vue, Vite builds the entry. One package is added, only for building: `markdown-it`, which turns the lawyer's Markdown into HTML. Reading Markdown with code of our own would save a dependency that never reaches a browser and risk a clause of the offer.
- **The pictures for links** (1200 × 630, the page's headline without the product's name) are made by `make site-pictures` with the browser of Playwright, which is there for the tests, and are committed. The build of the image has no browser. `make verify` fails if a headline has changed since its picture was made.
- **They are files of the web image,** served by Caddy next to `app.html`. The two share fonts and tokens and nothing else, so a visitor doesn't load the app and a user doesn't load the pages.
- **The page works without a script.** Text, links and the end state of every picture are in the HTML. A small script per page adds motion and the interactive parts.
- **Names of the installation are filled in when the container starts.** The image is the same for the test server and production ([Releasing a version](../spec/operations/releasing.md#releasing-a-version)), but the address, the product's name and the seller are settings. The pages hold them as `%SITE_URL%`; the start script puts the escaped values in, and refuses to start if one is missing or a name is left over. `SITE_NAME` alone has a value of its own, "YourPipe", as in the program.
- **Prices come from the server,** by a request of the page to `GET /accounts/site`, because a platform administrator changes them at any time and a second copy would be wrong some day. What stands there without them is in [Prices on a page](../spec/public-site/pages.md#prices-on-a-page).
- **`/` is the public first page.** The product keeps its addresses and begins at `/start`. A cookie without any secret tells the proxy to lead whoever is signed in from `/` to `/start`.

## Alternatives

- **The app draws the public pages too.** Nothing to build, and the search engines get an empty page first. This is what the owner's request excludes.
- **Nuxt or a server that renders each request.** A second program to run in production, and a rewrite of the build, for pages that change with a release.
- **A site builder or another generator, such as Astro or VitePress.** Good tools, and a second set of components, tokens and tests beside the first. A look like the product's would be made twice.
- **`vite-ssg`.** Does what our script does, and is one more dependency between us and Vite's next version. Our script is about a hundred lines.
- **A subdomain for the product.** Cleaner to serve. It needs a second certificate and origin, and the first page would lose what the domain earns.
- **Prices put into the page by the proxy.** Caddy can include an answer of the program into a page. Then the prices are in the first answer, and the page fails when the program does.

## Measured

On 27 December 2026, on the laptop of the first measurements, with the pinned versions:

- A component with a list and a scoped style was rendered to complete HTML by Vite's build for the server and `renderToString`, without another package. A style that carries data (`:style="{ '--i': n }"`) comes out as an attribute, so the security policy has to allow style attributes.
- One `Caddyfile` served, in one container: the public pages, 308 from `/ceny` to `/ceny/`, the app under each of its addresses with `X-Robots-Tag: noindex`, 302 from `/` to `/start` with the cookie, 404 with our page for an unknown address and for `/app.html`, 404 for `/internal/`, 503 with the usual JSON for `/api/` while the program is down.
- The start script filled a name with `&`, `"`, `|` and a backslash correctly, and stopped with the name of a missing setting. The image has BusyBox: its `grep` knows no `--include`, so files are chosen with `find`.

## Consequences

- A new text on a public page needs a release. Releases are cheap, and texts are reviewed like code.
- The prices are not in the first answer. A search engine that runs no script sees "Цены" and no numbers.
- A new address of the app has to be added to the `Caddyfile` too. A test compares it with the router and the table in [Addresses](../spec/interface/frontend.md#addresses).
- The build has two entries and the tests one more kind: what stands in the HTML before any script ran.

## What would make us think again

- More than about a hundred pages, or people who write them without a developer: then a place to edit them.
- Yandex shows prices of competitors and not ours.
