# Releasing

Summary: how a version is released and taken back, what has to be true before the first customer, and how the parts are kept current.
Read this when: you release a version, change the script for it, or prepare the launch.

A rule without a source is my own choice. It is made for a small team with one server and 30 to 300 buildings at first ([evidence](../../discovery/evidence.md#what-the-owner-told-us)).

## Releasing a version

1. A merge to `main` builds the images in CI: `web`, `server`, and `standins` for the test server, names them after the commit and puts them into GitHub's registry. They hold no customer data. The server reads them there with a token that can do nothing else.
2. A person starts `deploy/release.sh <commit>` on the test server, looks at what changed, and then on the production server. Nothing is released by itself, and sessions have no access to the server.
3. The script fetches the images, checks in production that the last backup is younger than 26 hours, runs `server -migrate` while the old version goes on serving, and replaces the program. Caddy holds requests for up to 30 seconds while the program starts, so people see a slow answer and no error.
4. It then asks `/healthz` and runs `server -check -release`, which looks only at what a new version can have broken: all its migrations have run, every published profile and template can be read, the PDF converter answers, and no event was parked since the start. If either fails within 2 minutes, the script puts the old image back and says so. Other findings, such as a full disk, don't take a release back.
5. Where `SITE_INDEXED` is `yes`, it tells IndexNow the addresses of the sitemap whose day of change is newer than the release before. If that fails, it says so and the release stands.

**Taking a version back** is the same script with the older commit. That works because every migration fits the version before it (S-11, [rule](../../adr/0005-storage-and-migrations.md#decision)). Going back over two releases is not promised.

`/healthz` answers 200 if the program reaches the database and all migrations that it knows have run. Newer ones don't matter, because an old version has to run beside them. It names no version to the outside.

## Before the first customer

`deploy/ready.sh <address>` checks what a script can see and prints the rest as questions. Until none is open, `SIGN_UP` holds [our own addresses and the bank's](../first-day.md#signing-up), so nobody else gets in; setting it to `open` is the launch.

| What | Who | Checked by |
| --- | --- | --- |
| Hosting, mail and backup companies in Russia, each with a contract for processing data on our behalf (D-24) | owner | question |
| Registered with Roskomnadzor as an operator of personal data | owner | question |
| Offer, policy and consent from the lawyer, none a draft; how long an [accepted consent](../leaving.md#what-we-keep-about-people) is kept | owner, lawyer | the pages of the site |
| Seller's name, INN, OGRN, address, telephone, email | owner | settings |
| Tax system and VAT rate for receipts | accountant | settings |
| T-Bank's contract, and its own check of the site, for which the public pages have to be up; one real payment and its refund | owner | question |
| Product's name and domain; rights to use the look that follows DTF (D-09) | owner | question |
| Both [prices of a building](../paying-and-leaving.md#prices-and-sums) are set | owner | `GET /accounts/site` |
| Mail arrives at Yandex, Mail.ru and Gmail and not in the spam; SPF, DKIM, DMARC | session, owner | the script looks up the records |
| All [headers](proxy-and-limits.md#headers-of-every-answer); `http` and `www.` lead on; every address of the sitemap answers 200 | session | the script |
| The site is known to Yandex Webmaster and Search Console, and the sitemap is handed in | owner | question |
| A backup was [rehearsed](data-and-backups.md#backups); an alarm has rung a real phone | owner, session | `server -check`, question |
| `make load-test` on the real server | session | question |

## The first platform administrator

`server -platform-administrator <email>` sets the mark on a user, `-remove` before the email takes it away. A lost [second factor](../access.md#signing-in) is reset here too. It runs on the server with the owner's rights. No request does this.

## Keeping it current

Security updates of the machine install by themselves at night. Images and libraries are pinned, and a weekly CI job lists newer versions and known holes (`govulncheck`, `npm audit`); an update is a pull request like any other. PostgreSQL's minor versions are taken within a month, after a rehearsal.
