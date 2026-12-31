# Settings

Summary: every setting and secret of an installation, and the flags of the program.
Read this when: you add or read a setting, or start the program in another way.

A rule without a source is my own choice.

## On the server

In `/etc/yourpipe/env` on the server, readable by root only. None is in the repository, in an image or in a log. A missing one that is needed stops the start and is named.

| Name | Meaning |
| --- | --- |
| `DATABASE_URL`, `CALL_SECRET`, `PDF_URL` | as in [Of the program](#of-the-program) |
| `DATABASE_OWNER_URL` | for the commands that a person or a timer starts: `-migrate`, `-check`, `-measures`, `-remove-closed`, `-platform-administrator`, `-rehearsed`, `-backed-up`. The program that serves people never gets it |
| `SITE_URL` | the address in links, and the only `Origin` that is accepted |
| `SITE_NAME` | the product's name in the head of each page and in mails, at most 15 characters, so that [titles](../public-site.md#being-found) stay short; "YourPipe" if it is not set, in the program and in the web container, until the owner has chosen one |
| `SITE_INDEXED` | `yes` only in production: search engines may list the public pages. It is also how scripts and `server -check` know production: elsewhere nothing asks for backups or a rehearsal. `ready.sh` finds a production server that has it wrong |
| `SIGN_UP` | `open`, or the addresses that may sign up before the [site is open](../first-day.md#signing-up), with commas between them; `open` in development, in the tests and on the test server |
| `SITE_PROOFS` | name and content of the files by which Yandex Webmaster, Search Console and IndexNow know the site; may be empty |
| `SELLER_NAME`, `SELLER_INN`, `SELLER_OGRN`, `SELLER_ADDRESS`, `SELLER_PHONE` | who sells the product, on the public pages; the number of a sole trader is called ОГРНИП there (D-57). These, `SITE_…` and `SUPPORT_EMAIL` are also given to the web container, which [fills them in](../../adr/0011-public-pages-as-finished-html.md#decision) and doesn't start without them, `SITE_NAME` and `SITE_PROOFS` aside |
| `MAIL_URL`, `MAIL_FROM` | server with user and password; sender |
| `TBANK_TERMINAL`, `TBANK_PASSWORD`, `TBANK_URL` | card payment; without them the page offers payment by invoice only |
| `RECEIPT_TAXATION`, `RECEIPT_VAT` | tax system and VAT rate on receipts, in the bank's words; needed with the three above |
| `SUPPORT_EMAIL` | shown where people are asked to write to us |
| `ALERT_EMAIL`, `ALERT_URL` | where `server -check` sends [findings](monitoring.md#what-wakes-a-person-up): a mail, and a `POST` with one line of text, for a service that rings a phone |

`CALL_SECRET` and the passwords are changed once a year and at once when somebody with access leaves. A changed `CALL_SECRET` needs a restart of all processes and nothing else.

## Of the program

| Name | Meaning |
| --- | --- |
| `DATABASE_URL` | the database, as `yp_app` |
| `DATABASE_OWNER_URL` | the same as its owner; only for the [commands](#on-the-server) that a person or a timer starts, never for the program that serves people |
| `CALL_SECRET` | signs calls between processes; at least 32 random bytes, the same in all of them |
| `PDF_URL` | the converter from Excel to PDF, needed where `journals` runs |
| `SITE_…`, `SIGN_UP`, `SELLER_…`, `MAIL_…`, `TBANK_…`, `RECEIPT_…` | the site's address and name, and who sells the product; the mail server; card payment and its receipts: see [On the server](#on-the-server) |
| `-run`, `-peers` | the modules of this process, all of them if left out; where the others are |
| `-listen`, `-migrate` | the address, `:8080` if left out; migrate and stop |
| `-parked`, `-retry <consumer>/<event>` | list the parked events and stop; give one a new start and stop |
| `-check`, `-measures`, `-remove-closed`, `-platform-administrator`, `-rehearsed`, `-rehearsal-user`, `-backed-up`, `-quiet` | commands and a mode; the other documents of this folder say what each does |
| `-pool`, `-workers` | connections, and workers for each consumer; 20 and 1 if left out, as [measured](../../adr/0001-one-program-made-of-modules.md#measured) |

A process with a missing or empty setting it needs does not start, and says which. This includes a module it calls that neither runs here nor has an address.
