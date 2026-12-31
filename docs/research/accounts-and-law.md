# What we owe people whose data and money we handle

Research of 31 December 2026, for whoever writes `access`, `first-day`, `paying-and-leaving` and `operations`, and builds from them. It changes no decision: what it says against one is marked **For the owner**. What needs a professional's word is marked **Lawyer** or **Accountant**. Nobody with a law degree has read this.

"152-FZ" is the law on personal data, "54-FZ" the law on cash registers and receipts, "the consumer law" is No. 2300-1, "the Code" is the Civil Code. The laws were read at ConsultantPlus on 31 December 2026 in the edition it shows as current. For 152-FZ that includes law 459-FZ of 28 December 2026. "ASVS" is OWASP's [Application Security Verification Standard 5.0.0](https://github.com/OWASP/ASVS/tree/v5.0.0/5.0) of 30 May 2025.

## What changes for our product

1. **We don't know who our customer is.** The payer is a user with a name and an email (D-36). No table holds the company, its INN or its address. Without them there is no invoice, no closing document, no correct receipt for a company's card, and nobody to give us the instruction in point 2. It also decides whether consumer law applies, and with it refunds. Ask for the company before the first payment.
2. **The contract starts too late and lacks a part.** The offer is accepted by paying, so for up to 75 days of trial we hold a company's data without any contract. Names and telephone numbers that a company enters about its staff are processed on its behalf. The law wants a written instruction for that, with a fixed list of contents. Accept the offer when an organisation is created, and put the instruction into it.
3. **"The platform refunds nothing" is not safe as a sentence.** A customer may leave a service contract at any time and pays only our actual costs. Between businesses a contract can settle the consequences differently; with a consumer it can't.
4. **A prepaid term probably needs two receipts,** one when it is paid and one when the service has been given. We planned one.
5. **Deleting has to be proven.** For each person whose data we erase, the law wants a signed act and an extract from a log, both kept for 3 years. We log an id and a number of rows, for 30 days.
6. **Payments are kept too briefly.** The law counts five years from the end of the year, we count from the payment.
7. **Security is mostly where it should be.** Isolation between organisations does what OWASP asks. Seven smaller things are missing, among them a check against common passwords, a second factor for platform administrators and a virus scan.

Points 1 to 3 touch D-27, D-28 and D-36, so the owner decides them.

## What we assumed without a source

| Our text | Verdict |
| --- | --- |
| Consent has to stand apart from every other text ([First day](../spec/customers/first-day.md#consent-and-offer)) | right, article 9 |
| An account needs a consent (I-17) | [perhaps not](#consent-or-contract): a contract is a basis of its own |
| Removing the account withdraws the consent, and everything is gone at once | the period is right, [the proof is missing](#deleting-has-to-be-proven) |
| The name stays in the organisation's records | [fits](#the-company-is-the-operator-we-act-for-it) if the company instructs us |
| 24 and 72 hours for a leak ([Backups and recovery](../spec/operations/recovery.md#when-data-has-leaked)) | right, but [two addressees are missing](#a-leak-has-four-addressees) |
| Payments are kept for 5 years after the payment | [too short](#payments-are-kept-until-the-end-of-the-fifth-year) |
| One receipt, made from `Init` (our old text on [paying](../spec/customers/paying.md#paying-by-card)) | [probably incomplete](#a-prepaid-term-needs-a-second-receipt) |
| "Продлевать автоматически" is ticked at first | [avoid](#renewal-has-to-be-chosen) |
| The password rules and the figures for Argon2id | the figures are [OWASP's minimum](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html); a check against common passwords is missing |

## Personal data

### Consent or contract

**A contract is enough for what the contract needs; consent is for the rest.**
Source: 152-FZ, [article 6](https://www.consultant.ru/document/cons_doc_LAW_61801/315f051396c88f1e4f827ba3f2ae313d999a1873/), part 1, point 5; [article 9](https://www.consultant.ru/document/cons_doc_LAW_61801/6c94959bc017ac80140621762d2ac59f6006b08c/). Roskomnadzor's experts, as [written down by a law firm](https://birchlegal.ru/upload/iblock/de1/6igfhh03gn237wplzwt39vs35z13zcjd.pdf) after its open day, 27 August 2025.
What it says: data may be processed without consent if a contract with this person needs it. The experts call consent a reserve for what goes beyond the contract. Where it is used it has to stand apart from every other text, and we have to prove it.
For us: name, email and password are needed for the service. But an invited colleague has no contract with us: their company has. For them the box is the simpler proof.
Do: keep the box, the stored version and I-17. Let the consent and the policy name the same data and purposes. The policy is linked on every page that asks for a name or an email, as article 18.1 demands. **Lawyer:** whether the box can go for someone who accepts the offer themselves.
Confidence: high for the law, medium for the experts' view, which we know from notes only.

### The company is the operator, we act for it

**What a company enters about its people we process on its instruction, and the instruction has a fixed list of contents.**
Source: 152-FZ, article 6, parts 3 to 5; the same notes on hosted software.
What it says: the operator may instruct somebody else by contract, with the consent of the person unless a law says otherwise. The instruction names the data, the operations and the purposes. It binds us to secrecy, to databases in Russia, to the measures of articles 18.1 and 19, to show on request that we take them, and to report a leak to the operator. The person holds the company responsible, the company holds us. We needn't ask the person ourselves. According to the notes, a supplier who only delivers software needs no instruction; one who stores the data does. A further helper needs to be allowed by the first instruction.
For us: this covers the responsible person and telephone on the form, the names in old journals and uploaded files, and the names in the record of changes. For the accounts themselves and for payments we are the operator. Our documents don't make this difference, and no text contains the instruction. [LeadPlan](https://leadplan.ru/terms), section 9.4, shows how a small Russian service puts it into its offer.
Do: put the instruction into the offer, with this list: name, position and telephone of the responsible person, names in files, names of members. Name hosting, backup and mail as helpers. Then a name can stay in a company's records after its account is gone, because the company still needs it. **Lawyer:** the wording, and whether the company has to confirm that it has its people's consent.
Confidence: high that it is needed, medium that accepting an offer online is enough as its form.

**The trial has no contract at all.**
Source: the Code, [articles 437](https://www.consultant.ru/document/cons_doc_LAW_5142/1a77b2ec302d6a384a228dff59e53680ccffaaca/) and [438](https://www.consultant.ru/document/cons_doc_LAW_5142/912ecd30f8655752c373ce4bde835b3832154b11/); the offers of [МойСклад](https://www.moysklad.ru/oferta/) (3 April 2026) and LeadPlan.
What it says: an offer is accepted by an answer or by doing what it asks. LeadPlan names registration as the acceptance. МойСклад's offer covers its 14 days of trial, which begin with registration, and has the user assure that whoever accepted was authorised.
For us: our offer is accepted by paying. In a trial of up to 75 days (D-26) a company uploads real files, closes periods and hands journals to its supplier, while nothing says who is liable for what.
Do: whoever creates an organisation accepts the offer for it. One sentence with the link stands beside the button, and version, moment, user and organisation are stored. Paying accepts the version of that day, as now. Whoever only joins accepts nothing for the company.
Confidence: high for the gap, medium for this moment being the best one.

### Deleting has to be proven

**Erasing a person needs an act and an extract from a log, kept for 3 years.**
Source: 152-FZ, [article 21](https://www.consultant.ru/document/cons_doc_LAW_61801/d3fe43a7c415353b17faab255bc0de92bea127da/), parts 4 to 7; Roskomnadzor's [order 179](https://pravo.ppt.ru/prikaz/roskomnadzor/n-179-273960) of 28.10.2022, in force until 1 March 2029, read in a copy.
What it says: data goes within 30 days after its purpose has ended or the consent was withdrawn. If somebody demands that processing stops, there are 10 working days. If erasing in time is impossible, the data is blocked and erased within 6 months. The extract names the person, or something that points to exactly this person, the kinds of data, the system, the reason and the day. The act has the same, with our name and address, the way of erasing, and who did it, with a signature. It may be electronic if it is signed as the law on signatures demands.
For us: `-remove-closed` logs an id and a number of rows, and the log lives for 30 days. Removing an account leaves nothing that proves it. Mails, invitations and sessions are erased every day as well.
Do: a table for erasures: user id, or the id of the invitation or organisation, the kinds of data, reason, day. No name and no email, so that the proof doesn't keep what was erased. Rows go after 3 years. A command prints a month of them as an act to sign. Let backups go within 30 days of the erasure, as they do now. After restoring an older state, erase again what the table names, from a copy that lies outside the database. **Lawyer:** whether an id is enough, whether one act a month may stand for the daily clearing, and whether data in backups counts as blocked.
Confidence: high for the duty, medium for the form.

**Requests by letter have a deadline too.**
Source: 152-FZ, [article 20](https://www.consultant.ru/document/cons_doc_LAW_61801/7aeb0acd5aa76dbc888a07e52ca06a92568c6e96/).
What it says: 10 working days to tell a person what we hold about them, 5 more with a reasoned notice; 7 working days to correct what is wrong.
For us: the policy will name a letter as one way, and nobody is told what to do when one arrives. Some letters will come from people without an account, such as the responsible person on a form.
Do: a page in the operations area: who reads the mailbox, the deadlines, and a command that shows what is stored for an email. Requests about data in a company's files are passed to that company.
Confidence: high.

### A leak has four addressees

**Roskomnadzor, the state's system against computer attacks (ГосСОПКА), the companies concerned, and the owner.**
Source: 152-FZ, article 21, part 3.1; [article 19](https://www.consultant.ru/document/cons_doc_LAW_61801/ca9e5658710519f09ab2fdb8196fcb3eb024a051/), part 12; article 6, part 3. Fines: the Code of administrative offences, [article 13.11](https://www.consultant.ru/document/cons_doc_LAW_34661/1f421640c6775ff67079ebde06a7d2f6d17b96db/).
What it says: 24 hours for the fact, the supposed cause, the harm and a contact person; 72 hours for the result. Not reporting costs a company 1 to 3 million ₽. The fines for the leak itself begin at 1 000 people, with 3 to 5 million ₽.
For us: with a few hundred users the silence would cost more than the leak. Our text names only Roskomnadzor. To say whom it concerned, we need the log of requests, which lies for 30 days on the machine that was broken into.
Do: add the other addressees and a prepared letter to the runbook. Copy the log to another place every day, for example with the backup.
Confidence: high for the duties.

**One form serves the first two.**
Source, looked up on the evening of 31 December 2026: the FSB's order 77 of 13.02.2023, as [Kaspersky's collection of rules](https://regulhub.kaspersky.ru/decrees/prikaz-77) explains it.
What it says: an operator that isn't part of the critical infrastructure fills in the notice on Roskomnadzor's website, within 24 hours, and the result there within 72. Writing to the state's centre itself is a way to ask for help, not a duty. One [consultant](https://www.credos.ru/articles-info/gossopka-nkcki-chto-eto/) advises to tell both.
For us: we are such an operator, so one form is enough. The companies concerned we tell ourselves.
Confidence: medium. The order itself was not read, and a [letter of the centre](https://www.garant.ru/products/ipo/prime/doc/413381036/) of January 2026 could not be opened in a readable form.

### Before the first real person

**The notice to Roskomnadzor comes before the first real name, not before the launch.**
Source: 152-FZ, [article 22](https://www.consultant.ru/document/cons_doc_LAW_61801/d996966e22e1320c9de1ab82d9f6be12c3d9d765/) and [article 18.1](https://www.consultant.ru/document/cons_doc_LAW_61801/eeeebe22bf738fd65bb66b95cc278911ae2525ee/); article 13.11, part 10.
What it says: the notice goes in before processing begins; changes follow by the 15th of the next month. A company also names a responsible person, writes its internal rules, and assesses the harm a breach could do. No or a late notice costs 100 000 to 300 000 ₽.
For us: a keeper who tries the product before launch is already a real person. Our old list had the notice, but not the rest; [the new one](../spec/operations/launch.md#before-the-first-real-person) has both.
Do: add to the list: the responsible person, the internal rules, the assessment of harm, the level of protection with its threats, the list of who may see the data, and the contracts with hosting, backup and mail. Tie it to the first real person.
Confidence: high.

**We need the lowest of four levels of protection.**
Source: government decree 1119 of 01.11.2012, [requirements](https://www.consultant.ru/document/cons_doc_LAW_137356/8c86cf6357879e861790a8a7ca8bea4227d56c72/), points 12 and 13; FSTEC's [order 21](https://www.consultant.ru/document/cons_doc_LAW_146520/) of 18.02.2013, annex.
What it says: level 4 holds for ordinary data of fewer than 100 000 people who aren't our staff, if threats come neither from hidden features of the operating system nor from those of the program. It asks for guarded rooms, safe media, an approved list of who has access, and assessed security tools where a threat can't be met without them. The order adds measures. Among them are roles with the least rights, a limit on failed sign-ins, a record of security events, control of updates, protection of data on its way, and virus protection that is kept current.
For us: most of it is there. Virus protection is not.
Do: see [the table](#what-is-missing). **Lawyer** or a specialist: whether ordinary TLS and PostgreSQL's own means are enough, or an assessed product is needed. That could cost more than the server.
Confidence: high for the level, low for the last question.

**Data in Russia: we comply, and the new exception isn't for us.**
Source: 152-FZ, [article 18](https://www.consultant.ru/document/cons_doc_LAW_61801/cbf4e15b7c330f9372e876cdf2bc928bad7950ef/), part 5; article 13.11, part 8.
What it says: data of Russian citizens may not be recorded or stored in databases abroad when it is collected. Since 28 December 2026 the president may allow exceptions by decree. The fine is 1 to 6 million ₽.
For us: D-24 holds. The weak places are around it: the service that rings a phone, the one that asks whether the site is up, and GitHub, where the sample file lies.
Do: alarms carry no name, email or address. Customers' files with a person in them don't go to GitHub; the owner already removes these by hand.
Confidence: high.

### Signing in

**Email and password on our own site is allowed. "Sign in with Google" isn't.**
Source: law 149-FZ, [article 8](https://www.consultant.ru/document/cons_doc_LAW_61798/78b773a28f3ad19eb234697b20ab1d48c09f748a/), part 10; Code of administrative offences, article 13.55, added by law 199-FZ of 26.06.2026.
What it says: a Russian site that lets people sign in uses a mobile number, the state's sign-in, the state's biometric system, or another system whose owner is a Russian company under Russian control or a Russian citizen without a second citizenship. A company that doesn't pays 500 000 to 700 000 ₽.
For us: our own sign-in is the fourth way. That it covers email and password, also with a Gmail address, is what [lawyers write](https://shewzov.ru/articles/fines-and-a-ban-on-using-foreign-email-addresses/); we found no word of the ministry.
Do: write down that no foreign sign-in is ever added. **For the owner:** does whoever will own the site meet the condition on citizenship or control?
Confidence: high for the text, medium for the reading.

## Contract and money

### Who the customer is

**A company buys, not a person, and we have to know which.**
Source: the consumer law, [preamble](https://www.consultant.ru/document/cons_doc_LAW_305/): a consumer is a citizen who buys only for needs that have nothing to do with business. МойСклад's offer: the service is for business only, and the consumer law doesn't apply. 54-FZ, [article 4.7](https://www.consultant.ru/document/cons_doc_LAW_42359/7a607e9ee7058b0c3bcb22e564e88190964aee72/), point 6.1, and [article 2](https://www.consultant.ru/document/cons_doc_LAW_42359/0c17a4091d18f33af58d3c20e17e1ac7f808242e/), point 9.
What it says: a payment by card between companies needs a receipt with the buyer's name and INN. A bank transfer between companies needs no receipt. If the seller doesn't know that a person pays for a company, the receipt is that for a private person, as [the tax office explains](https://www.consultant.ru/law/podborki/kkt_pri_raschetah_cherez_podotchetnyh_lic/) (read as an excerpt).
For us: we store a user's email and the last digits of a card. An employee who pays with their own card gets a receipt without their company's name, and their bookkeeper has to be talked into accepting it. We couldn't even say afterwards which company we served: once the user has removed their account, the payment names nobody.
Do: before the first payment ask who pays: a company or a sole trader, INN, for a company also KPP, name, address, and an email for documents. Check the INN by its check digits. Keep it with the payment as it was on that day, for as long as the payment. Leave the trial without these questions. **For the owner:** we recommend selling to companies and sole traders only. D-36 can stay: the user pays, but for a named company.
Confidence: high for the receipt between companies; medium that a sentence in an offer keeps the consumer law away if a private person does pay.

### Invoice and closing documents

**Customers expect to pay by invoice and to get a closing document without asking.**
Source: МойСклад's offer; [Битрикс24](https://helpdesk.bitrix24.ru/open/28080580/); the law on bookkeeping, [article 9](https://www.consultant.ru/document/cons_doc_LAW_122855/b24121ba7152f33673608559f2ca844ef5b6a74c/).
What it says: each business event needs a document with its name, date, both sides, what and how much, and signatures. Both services take cards and transfers. Битрикс24 gives an invoice [10 calendar days](https://helpdesk.bitrix24.ru/open/27017682/) to be paid and warns that a transfer takes some (read as a search excerpt on 31 December 2026). МойСклад puts a universal transfer document (УПД) into the account two working days after a tariff counts as delivered, and sends it by electronic exchange (ЭДО) on request. Битрикс24 sends its documents within 1 to 5 working days, by exchange or into the account.
For us: D-27 has the invoice as the way out for whoever can't pay by card, "outside the platform". Nothing on the page asks for one, and no text mentions a closing document. A managing company with 100 buildings pays 15 000 ₽ a month. We expect most to want an invoice, but found nobody who says so.
Do: beside "Оплатить картой" stands "Получить счёт". It takes the company's details and the number of units and tells a platform administrator. The invoice and the УПД may be made in our bookkeeping program at first. On the page of the subscription each payment shows its receipt or its documents, or says when they will come. **For the owner:** whether this is in the first version, and which service exchanges the documents.
Confidence: high for what others do, medium for our customers. Ask the first three.

### Refunds

**The customer may leave, and then a refund is a matter of the contract, not of our wish.**
Source: the Code, [article 782](https://www.consultant.ru/document/cons_doc_LAW_9027/e21d6a868cf614117afa2f93877215e487cd4aee/) and [article 429.4](https://www.consultant.ru/document/cons_doc_LAW_5142/b249909d7a07e016e688ee12687c85877017b515/); the consumer law, [articles 32](https://www.consultant.ru/document/cons_doc_LAW_305/758e2cfdf136a621c8f66dcb3372b772c7b5e6e8/) and [16](https://www.consultant.ru/document/cons_doc_LAW_305/9eb0f127ead4dc57e7d0a9d4954cf264c4b3cea8/); the Supreme Arbitration Court's [ruling 16](https://www.consultant.ru/document/cons_doc_LAW_161322/) of 14.03.2014, point 4; the Supreme Court's [ruling 49](https://rg.ru/documents/2019/01/11/dogovor-dok.html) of 25.12.2018, point 33.
What it says: the customer of a service may leave at any time and pays the actual costs. The parties may agree on other consequences. A consumer has the same right, and a contract can't take it away. In a subscription contract (абонентский договор) one pays for the possibility, used or not; if it is unclear whether the contract is one, that rule doesn't help.
For us: D-28 says that we refund nothing except what the law requires. For a consumer that exception is nearly everything. Whoever paid 50 000 ₽ for a year and leaves after 100 days could ask for up to 36 301 ₽, less our costs. МойСклад, which sells to businesses under a licence, writes that a paid tariff isn't refunded.
Do: call the contract a subscription contract or a licence in so many words, and write what happens when somebody leaves early. The page shouldn't promise more severity than the law allows: "как написано в оферте" is enough. The platform needs what it has, a noted refund that ends the term, and the refund's own receipt. **Lawyer:** service or licence, see [below](#tax-decides-the-price). **For the owner:** offering the days left of a yearly term back would cost little and take the argument away.
Confidence: high for the articles; we read no judgment about software sold to a company.

### Renewal has to be chosen

**No box is ticked for the payer, and taking a card back works at once.**
Source: the consumer law, article 16, point 3.1 (since 1 September 2025), and [article 16.1](https://www.consultant.ru/document/cons_doc_LAW_305/287ba272fb77db736b18354d3eec00164e7fd104/), point 4.2, added by law 376-FZ of 15.10.2025, in force since 1 March 2026.
What it says: the seller may not tick consent to additional paid services for the consumer. For subscriptions on the internet the seller may not charge a card whose use the consumer has refused, and has to accept the refusal online too.
For us: the second rule we meet: the payer removes the card on the page. The first speaks of additional services; whether a renewal is one is open, and a company isn't a consumer. But a box that is ticked beforehand is the kind of thing it was written against, and an unexpected charge costs a customer's trust.
Do: two equal choices, "Продлевать автоматически" and "Оплатить один раз", neither chosen beforehand. Under the first stand amount, day and how to stop it. D-28 then holds for whoever chose it. A cancellation or a removed card also stops the repeated charges on days 3, 7 and 14; test this. When a new card replaces the old one, the old token is forgotten at the bank too. **For the owner:** probably fewer will renew by themselves than with a ticked box.
Confidence: high for the law on consumers, medium for our case.

### A prepaid term needs a second receipt

**The first receipt says that money came in advance, the second that the service was given.**
Source: 54-FZ, [article 1.2](https://www.consultant.ru/document/cons_doc_LAW_42359/d2fc933bc5ec367e9a8713330510af5d9e1a3fe4/), point 2.1; the tax service's [letter AS-4-20/16571@](https://www.b-uchet.ru/ndoc/385741/) of 21.08.2019; T-Bank, [SendClosingReceipt](https://developer.tbank.ru/eacq/api/send-closing-receipt), read as a search excerpt only, because the page didn't open from here.
What it says: setting off an advance is a settlement of its own. For services in electronic form, bought by private people, one receipt a month may cover all set-offs, within 10 days after the month and without sending it to anybody. The tax code's [list of such services](https://www.consultant.ru/document/cons_doc_LAW_28165/ae4f89299a9012dee14fc5628d79101eb39263f8/) includes remote access to programs. Between companies, says the letter, a set-off is no payment by card, so it needs no receipt. A [reseller of Контур](https://kontur.esfin.ru/news/1126) reads the rules differently if the advance came by card. T-Bank asks for a second receipt even after full prepayment. It takes one only for a confirmed payment whose first receipt was marked `full_prepayment`, `prepayment` or `advance`, says an excerpt of the same page (31 December 2026). It asks for the first in `Init` and marks a receipt as "full payment" unless told otherwise.
For us: our text sends one receipt and says nothing about how it is marked. Unmarked, it would claim that a year of service has already been given.
Do: mark the first as prepaid. Keep for each payment whether the second is due, when, and whether it went out; the timer sends it. With a company as the buyer the second may not be needed. **Accountant:** when a year counts as delivered, monthly or at its end, and whether the second receipt is due for a company's card.
Confidence: high that there are two for a private person, low for a company that pays by card.

### Tax decides the price

**Below 20 million ₽ of income there is probably no VAT; above it, 22 % or an exemption that has to be prepared.**
Source: the tax code, [article 145](https://www.consultant.ru/document/cons_doc_LAW_28165/8f399ec989074fdad875f9a672a1b091ea9bf05c/), point 1; [article 149](https://www.consultant.ru/document/cons_doc_LAW_28165/c8ebcedc9ddce9d959d6c520c3b0d602f71e8e12/), point 2, no. 26; [article 164](https://www.consultant.ru/document/cons_doc_LAW_28165/35cc6698564adc4507baa31c9cfdbb4f2516d068/), point 3.
What it says: whoever uses the simplified system is free of VAT as long as last year's income stayed within 20 million ₽ (for 2025 to 2028), and issues no VAT invoices. The normal rate is 22 %. Rights to use a program, also by remote access, are free of it if the program is in the register of Russian software.
For us: 300 buildings at 150 ₽ are 540 000 ₽ a year, so the limit is far away. But the exemption needs a contract about rights to a program, not about a service. МойСклад sells a licence for this reason.
Do: say on the page of prices whether VAT is in them. Tax system and rate stay settings, and each payment keeps the rate it was made with. **Accountant** and **Lawyer** decide together, before the offer is written: licence or service. It settles VAT, refunds and the kind of closing document.
Confidence: high for the figures, medium for what they mean for us.

### Payments are kept until the end of the fifth year

**Five years count from the end of the year, not from the payment.**
Source: the law on bookkeeping, [article 29](https://www.consultant.ru/document/cons_doc_LAW_122855/eb7eaf7415d317fa9daf978473137c9209c1e1d7/): at least five years after the reporting year.
For us: a payment of 15 January 2027 would be deleted on 15 January 2032. It has to stay until 31 December 2032.
Do: delete on 1 January of the sixth year after the year of payment, and keep the company's details with it.
Confidence: high.

### Is our subscription normal?

**Yes. What is unusual is how little a customer hears about price steps and documents.**
Source: [Бурмистр.ру](https://burmistr.ru/services/crm-sistema-dlya-uk-i-tszh/), for managing companies; [ЛЭРС Cloud](https://www.lers.ru/soft/lers-cloud/); МойСклад's offer; all read on 31 December 2026.

| | Counted in | Price | To try | Paid ahead |
| --- | --- | --- | --- | --- |
| Ours (D-26, D-28) | buildings or meters | 150 ₽ per building | one building, two journals | open (Q-37) |
| Бурмистр.ру | residents' accounts | 3.40 ₽, down to 0.72 ₽ for the largest; at least 2 500 ₽ a month | 2 months | 5 % for 3 months, 10 % for 6, 15 % for 12 |
| ЛЭРС Cloud | buildings | from 300 ₽; at least 1 200 ₽ a month | not stated there | not stated there |
| МойСклад | tariffs | not compared | 14 days | not compared |

For us: counting in buildings, a trial and paying ahead are what these customers know. Ten months' price for a year, our suggestion in Q-37, is 16.7 % off and close to Бурмистр's 15 %. Both others have a smallest monthly sum. We have none: one building brings 150 ₽ a month, and an invoice with its documents made by hand probably costs more than that.
Do: nothing in the model. **For the owner:** offer invoices from a smallest sum or for a year only, and use the 15 to 17 % for Q-37.
Confidence: high for the pages, medium that they are the right comparison.

## Security

**Aim for level 1 of ASVS and a chosen part of level 2.**
Source: ASVS 5.0.0: 345 requirements, of which 70 are level 1, 183 more level 2 and 92 level 3. OWASP's cheat sheets on [tenants](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) and [uploads](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html).
For us: we hold no card numbers and few personal data. The damage we fear is a stranger reading or changing another company's figures, and a keeper who can't work on the last evening. Level 1 fits as a whole; of level 2 what answers these two. We compared our documents with it. There is no program yet, so "met" means that the text demands it.

### What is met

| Requirement | Where |
| --- | --- |
| Isolation between tenants, held by the database, with a role that can't bypass it, set for one transaction, tested by breaking it (V8.4.1; tenants, 2) | [ADR-0007](../adr/0007-users-and-organisations.md), I-01 |
| Work in the background keeps its organisation (tenants, 5) | [ADR-0007](../adr/0007-users-and-organisations.md) |
| Membership is read with each request, so a removed member is out at once (V7.4.2) | [Access](../spec/customers/access.md#members-and-invitations) |
| Sessions with 256 random bits, listed, each can be ended; a new password ends the others (V7.2.3, V7.4.3, V7.5.2) | [Signing in](../spec/customers/signing-in.md#signing-in) |
| Changing the email needs the password (V7.5.1) | [Signing in](../spec/customers/signing-in.md#signing-in) |
| Uploads: type from the content, limits before and while unpacking, no external XML entities, never shown under our address (V5.2.1, V5.2.3, V1.5.1, V3.2.1) | [limits](../spec/operations/installation.md#files-from-outside) |
| Answers of the API aren't cached (V14.3.2) | [Architecture](../spec/system/architecture.md#the-path-of-a-request) |

Carry these over into the new areas word for word; they were hard to get right.

### What is missing

| What | Requirement | Do |
| --- | --- | --- |
| A new password isn't compared with common ones | V6.2.4, level 1: at least the 3 000 most common that fit our length | refuse those and the product's name; the list lies in the repository, no service is asked |
| The cookie `yp_session` has no protected name | V3.3.1, level 1 | `__Host-yp_session`: then no other name of our domain can set it |
| Nothing says how soon a known hole in a library is closed | V15.1.1, level 1 | write it down, for example 7 days if it can be reached from outside, else 30 |
| Signing out leaves data in the browser | V14.3.1, level 1 | clear what the page holds; send `Clear-Site-Data` |
| Platform administrators sign in with a password only, and one wrong profile changes everybody's numbers | V6.3.3, level 2 | a second factor by app for them. For customers later, if they ask |
| A session that is used every month never ends | V7.3.2, level 2 | an end after a fixed time as well, for example 90 days |
| No virus scan, though colleagues download each other's files | V5.4.3, level 2; FSTEC's order 21, measures АВЗ.1 and АВЗ.2 | scan uploads and old journals before anybody else may fetch them. Check first which scanner gets its updates in Russia |

**A free scanner exists, and its maker refuses Russian addresses.**
Source, looked up on the evening of 31 December 2026: a [report to ClamAV's developers](https://github.com/Cisco-Talos/clamav/issues/1996) of 18 December 2026; [instructions](https://sysadministrator.ru/clamav-ru/) by administrators; ClamAV's [requirements](https://docs.clamav.net/) and [release notes of 1.5](https://blog.clamav.net/2025/10/clamav-150-released.html); order 21 in a [copy](https://data-sec.ru/laws/order-21-protection-measures/).
What it says: the servers for the lists of viruses answer Russian addresses with 403, since March 2022 and still this month. People use mirrors, which ClamAV provides for in its settings. The lists are signed. The scanner wants 3 GB of memory and more. Order 21 has both measures, the scanner and its updates, in the set for level 4.
For us: a mirror could hold a list back, but probably not forge one, as we read the notes on signatures; so the age of the list has to be watched. Our server of 8 GB would be too small with it.
Do: try the mirrors from the test server. Read files also while the scanner is down, or a virus list stops a journal on the last evening.
Order 21 may have been replaced: a [draft](https://regulation.gov.ru/projects/169583/) of July 2026 named 1 September, and we found no number of a new order. The question to the lawyer about assessed tools has to name the order in force.
Confidence: high for the refusal, medium for the way round it, which we haven't tried.

**A stranger can lock a keeper out on the last evening.**
Source: OWASP's [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), on account lockout.
What it says: failed attempts are counted by account, not by address of the caller. But a lockout must not become a way to shut others out; the way through "forgotten password" can stay open.
For us: after 10 wrong passwords the right one is refused for up to 15 minutes. Whoever knows a keeper's email can repeat that all evening. A new password by mail ends the lock, but the next ten attempts start it again. Who is signed in already isn't affected.
Do: keep the rule. In a browser where this account has signed in before, known by a cookie of its own, count separately. OWASP's community describes the same as [device cookies](https://community.owasp.org/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies): a signed value for one account, given after each successful sign-in; failures with it count for this browser alone, all others together; a browser that uses its attempts up counts as unknown.
Confidence: high for the weakness and the way out, medium for how likely it is.

### The figures for signing in

**Ours meet level 1 of ASVS. The American standard asks for more in two places, and we choose otherwise.**
Source, read on 31 December 2026: ASVS 5.0.0, chapters [6](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x15-V6-Authentication.md) and [7](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x16-V7-Session-Management.md); [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html); OWASP's [Forgot Password Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html).

| | ASVS | NIST | We |
| --- | --- | --- | --- |
| Shortest password | 8, "15 strongly recommended" (V6.2.1) | 15 where it is the only factor, 8 beside a second | 10, with common ones refused |
| Kinds of characters, regular changes | none may be demanded (V6.2.5, V6.2.10) | the same | none |
| Longest password | at least 64 allowed (V6.2.9) | | 200 |
| Wrong attempts | limited and written down, without a malicious lockout (V6.1.1) | at most 100 in a row | 10 in 15 minutes, a known browser apart |
| End of a session | a fixed end, with the reason written down (V7.1.1, V7.3.2) | should be 30 days at the lowest level, 24 hours with two factors | 90 days; 24 hours for platform administrators |
| Without use | after a time by one's own judgement (V7.3.1) | none needed at the lowest level, 1 hour with two factors | 30 days; none apart for platform administrators |
| Link for a new password | short, once (V6.4.1, V6.4.3) | | 1 hour, once. The cheat sheet names no time, and advises not to sign anybody in by it |

For us: 15 characters would send more keepers to "forgotten password" on the last evening. What a shorter password loses, the limit on attempts mostly gives back, as long as our database isn't stolen. A keeper comes once a month, so an end after 30 days would mean a password at each visit.
Do: keep 10, 30 and 90. Raise the length if customers ask for it. A lost second factor has to be proven as strictly as it was set up (V6.4.4), so it is reset on the server and not by mail.
Confidence: high for the figures, medium for our reasons.

### How others let their support in

**The customer opens it for a set time and can end it; read-only seems to be rarer.**
Source: Salesforce, [granting login access](https://help.salesforce.com/s/articleView?id=000384334&language=en_US&type=1). About Zendesk and Okta we found only [reports by others](https://www.lochana.co/blog/admin-impersonation); Zendesk's own page didn't open from here.
What it says: at Salesforce each user grants access themselves, for the shortest time that is needed, may take it back at any moment, and its use is recorded with the time. The reports advise that a record names both the person of the support and the customer, because otherwise support's work looks like the customer's.
For us: D-22 has all of this and is stricter, since support changes nothing.
Do: nothing in the decision. Never let support act under a member's name.
Confidence: high for Salesforce, low for the others.

**Two things to write into the runbook.**
Source: the cheat sheet on tenants, on restoring and on monitoring.
What it says: a backup holds everybody's data. To give one tenant something back, restore apart, take only their rows and apply today's rights. Watch for refused attempts to reach another tenant.
For us: neither is described. Answering "doesn't exist" for another's id is right for the caller, but nobody of us learns that somebody is trying ids.
Do: describe the restoring for one organisation. Count such refusals by user, and tell us when one user collects many in an hour.
Confidence: high.

## Looked for and not found

- A judgment about refunding a prepaid program to a company, or about renewal boxes.
- A word of the ministry that email and password count as "another system", or of Roskomnadzor that an offer accepted online is enough as an instruction.
- What managing companies themselves say about paying for programs by card or by invoice.
- T-Bank's documentation: the site didn't open from here, also on the second try. Whether `RemoveCard` ends the repeated charges with this card is unknown, so we erase our own token as well. Look up the marks on receipts, the closing receipt and how a stored card is forgotten when the payment is built.
- Payment systems' own rules for repeated charges.

## Who can answer the rest

**The owner**
1. Do we sell to companies and sole traders only, and ask for their INN before the first payment? We recommend yes.
2. Is "Получить счёт" with closing documents in the first version, and from which sum on? We recommend yes, made by hand at first.
3. May renewal be a choice without a ticked box? We recommend yes.
4. What do we give back when somebody leaves in the middle of a year?
5. Who will be the seller: a company or a sole trader, under which tax system, and does the owner of the site meet the condition for [signing in](#signing-in)?

**A lawyer,** in the order of what waits for it: licence or service; the offer accepted when an organisation is created, with the instruction inside; what leaving early costs; consent beside the contract; the proof of erasure; whether assessed security tools are needed.

**An accountant:** both receipts and when a year is delivered; VAT; the УПД; five years.

**The first three customers**
1. Как вам удобнее платить за программу: картой или по счёту? Кто у вас это решает?
2. Какие документы нужны бухгалтерии и в каком виде: через ЭДО, PDF или на бумаге?
3. Удобнее платить каждый месяц или сразу за год?
4. Спрашивает ли ваш юрист договор и поручение на обработку персональных данных?
