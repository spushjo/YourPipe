# Pictures: public pages

What they have to do and may claim is in [Public site](../../../spec/public-site.md); if a picture differs, the text counts, and [some do](#what-is-wrong-in-them). They are of version `1798628573-a97a` of the design. Whole pages are 2 200 to 9 700 pixels high: cut out the part you need, or the text can't be read.

All can be played in the design: the [first page](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#play-Home), [prices](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#play-PagePrices), [an article](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#play-PageArticle), [the guide](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#play-PageGuide), [a legal text](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#play-PageLegal), and the first page [on a phone](https://claude.ai/artifact/2VFaVANL4bJ4MpuswTVqLe#play-HomePhone). "Play" in the dark bar switches the motion on where the computer has it switched off, and the design remembers it. The bar belongs to the design, not to the site. The key Escape leaves the playing there, so close the journal with its cross.

The first page is drawn at 360, 768, 1 280 and 1 920 px, the others at 360 and 1 280. An earlier look of all of them was refused on 28 December 2026 and is no longer in the design; its last version there is `1798627948-c103`.

| Picture | Shows |
| --- | --- |
| [page.png](page.png), [page-dark.png](page-dark.png) | the first page from head to foot |
| [page-phone.png](page-phone.png), [page-phone-dark.png](page-phone-dark.png) | the same at 360 px |
| [page-tablet.png](page-tablet.png), [page-tablet-dark.png](page-tablet-dark.png) | at 768 px |
| [page-wide.png](page-wide.png), [page-wide-dark.png](page-wide-dark.png) | at 1 920 px |
| [prices.png](prices.png), [prices-dark.png](prices-dark.png), [prices-phone.png](prices-phone.png) | prices |
| [article.png](article.png), [article-dark.png](article-dark.png), [article-phone.png](article-phone.png) | an article: the last days without readings |
| [guide.png](guide.png), [guide-dark.png](guide-dark.png), [guide-phone.png](guide-phone.png) | the guide to the journal, with a column chosen |
| [legal.png](legal.png), [legal-dark.png](legal-dark.png), [legal-phone.png](legal-phone.png) | a legal text: the offer |
| [window-waiting.png](window-waiting.png) | scene 1 before the archives are read |
| [window-day.png](window-day.png), [window-day-dark.png](window-day-dark.png) | scene 1 with the day that has to be checked |
| [window-correction.png](window-correction.png) | the same day while the right value is typed |
| [window-closed.png](window-closed.png) | scene 1 when all six are closed |
| [journal-dialog.png](journal-dialog.png) | the journal, opened to be read |
| [step-files.png](step-files.png) | step 1 |
| [step-rows.png](step-rows.png), [step-rows-read.png](step-rows-read.png) | step 2 before and after the corrected file; the first row was typed by hand |
| [step-journal.png](step-journal.png), [step-journal-dark.png](step-journal-dark.png), [step-journal-sent.png](step-journal-sent.png) | step 3 before and after "Отметить отправку" |
| [step-days.png](step-days.png), [step-days-came.png](step-days-came.png), [step-days-closed.png](step-days-closed.png) | step 4 with two estimated days, with the real readings, and closed again |
| [cards-waiting.png](cards-waiting.png) | the three cards with the second group open |

## What is wrong in them

Found on 31 December 2026 against [Public site](../../../spec/public-site.md). Nobody has redrawn them yet.

| Picture | Wrong |
| --- | --- |
| all | "30 дней"; "ООО", "ОГРН" |
| [first page](page.png) | "Приборы" and the headline "Цена за дом или за прибор"; 500 ₽; due on the 25th instead of the 26th; "за два дня"; what we don't do is missing |
| [step 4](step-days-closed.png) | [the corrected journal](../../../spec/public-site.md#the-first-page) |
| [prices](prices.png) | as above; the box ticked beforehand; no money back; invoice from 5 000 ₽ and who can buy are missing |
| [article](article.png), [guide](guide.png) | they repeat the last days, where the [mean of the last three full ones](../../../spec/numbers.md#days-without-readings) counts now: 69,40 Gcal and not 69,47, and [a line of −0,03](../../../spec/public-site.md#where-the-figures-come-from) in place of 69,37 |
| [offer](legal.png) | its words are placeholders; it is accepted when an organisation is created, not only by paying (D-53) |

## What is made up

- The month, 24.10 to 23.11.2026, of ул. Садовая, 12: organisation, building, serial number, person, telephone, file and all readings, also on the journal. The totals, masses and estimated days were computed from them with the rules of that day; today's are in `tools/reference/expected/site.json`.
- The five other buildings of scene 1 with their heat, the files of step 1, the three rows of step 2, the 120 buildings of the first card with their groups, and the people. Above the window stands "Дома и числа выдуманы".
- 500 ₽ a month and 5 000 ₽ a year for a building, 300 ₽ and 3 000 ₽ for a meter, as on the pictures of the [subscription](../subscription/README.md). Neither is a decision about the price, and the picture says so.
- The seller and its numbers are placeholders. So are the dates of the offer and of the article, and the words of the offer: a lawyer writes them.
- The mistakes on the guide's clips: the right figures are those of ул. Садовая, 12, the wrong ones were made from them.
