# macquarie-site

Files for www.macquariechiropractic.com. Squarespace loads `mcsite.js`, which draws the pages; `p/` holds the photos and `a/` the blog animations.

`posts/` holds the daily blog posts, newest first in `index.json`. Add one with `python3 tools/add_post.py draft.json`. Each post opens at `/blog?a=slug` and `/zh/blog?a=slug`.

Do not delete or rename these files, and keep this repository public, or the website falls back to the old Squarespace pages.

The home page takes turns every hour, 24/7 (Singapore time): the animated one in `m/en.json` and `m/zh.json`, and the classic one inside `mcsite.js`. The order flips each day. A visitor keeps the version they started with until 30 minutes after their last look at the home page. Add `?look=animated` or `?look=classic` to see either one. The caricatures of Dr Disney and Dr Ayden swap at random hours; `?mini=disney` or `?mini=ayden` shows one. If the animated page can't load, the classic one shows.

## Four languages

The language link in every header is a menu (English, Chinese, Malay, Tamil). Malay and Tamil cover the home page (animated and classic), First visit and Contact: `?lang=ms` or `?lang=ta` on `/`, `/special` and `/contact-us`. Their files are `m/ms*.json` and `m/ta*.json`. If one can't load, the English page shows. Blog posts are in English and Chinese only.

## Clinic promo pages

`/special-sbf`, `/special-amk` and `/special-srg` share one page that reads the clinic from the address, so each booking button opens that clinic's own calendar. They come in all four languages (`?lang=zh`, `?lang=ms`, `?lang=ta`). `tools/clinics.py` builds them from the First visit, Contact and home pages: run it again after changing prices, hours, the logo or wording there.

## Logo

The header logo is an inline drawing: the English wordmark, then 迈钶瑞 / 脊椎矫正 as outlines made by `tools/home/zhlogo.py`, so it looks the same on every phone.

## Festive extras (until 31 Dec 2026)

`festive()` in `mcsite.js` drops snowflakes for about 2.6 seconds when a page opens and shows a small card that plays the official "Last Christmas" video from YouTube. Both stop by themselves at midnight on 31 December 2026, Singapore time. The source is `tools/home/festive.js`; `addfest.py` puts it into `mcsite.js`.

## How the animated home page is built

The scripts are in `tools/home/`: `cari.py` and `anim.py` draw the caricatures, `inside.py` the spine close-ups, `tr1.py` and `tr2.py` hold the Malay and Tamil wording, and `minipage.py` writes every file in `m/`. They expect to run from `/home/claude/m`.
