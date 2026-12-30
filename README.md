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

## Festive extras (taken off 28 Dec 2026)

The snowflakes and Santa hats were removed on 28 December 2026 at the owner's request. Don't run `tools/home/hats.py` or `addfest.py` unless he asks for them again (change the end date first). `a/x/` holds the old pictures with hats and is no longer used.

## New Year fireworks (1 January 2027 only)

`newyear()` in `mcsite.js` (copy in `tools/home/newyear.js`) covers the screen with fireworks for 7 seconds, once per visit, on 1 January 2027 Singapore time. `?fireworks=1` shows it any day. It stops by itself.

## How the animated home page is built

The scripts are in `tools/home/`: `cari.py` and `anim.py` draw the caricatures, `inside.py` the spine close-ups, `tr1.py` and `tr2.py` hold the Malay and Tamil wording, and `minipage.py` writes every file in `m/`. They expect to run from `/home/claude/m`.

## Activities at the bottom of the animated home page

Ten scenes (MRT, soccer, pickleball, bus, skiing, running, basketball, golf, cycling, badminton), each ending in a fall or injury. The scene changes every 15 minutes; `?act=skiing` shows one. Drawn by `tools/home/sports.py`, put into `m/en|zh|ms|ta.json` by `rotate.py`.

## Blog animations

Every post opens with a joint moving on the inside: `a/j-*.svg`, drawn by `python3 tools/home/joints.py a`. `tools/add_post.py` lists them and stops one repeating within 6 posts. The older cartoon pictures still work for older posts.

## The doctors' faces (26 Dec 2026)
The heads on the animated home page and in `a/*.svg` are illustrations traced from the real profile photos in `p/`.
- `tools/home/faces/toon2.py` makes the drawing and its expressions (smile, blink, happy, shut, ouch, wow), `export.py` writes `faces.json`. Work folder: `crop.py` needs the two photos as `d.png` (Dr Disney, 499 x 750) and `y.png` (Dr Ayden, 662 x 892).
- `tools/home/swapfaces.py` puts them into `m/en|zh|ms|ta.json` and `a/*.svg`. Always run it last, after `minipage.py` / `anim.py`.
- After a touch-up of the drawing: `export.py`, copy `faces.json`, then `python3 tools/home/newfaces.py`.
- To go back to the drawn cartoons: `git checkout 5ed21bf -- a m/en.json m/zh.json m/ms.json m/ta.json`.

## Orthotic videos (29 Dec 2026)

`a/o-neck-back-*.mp4`, `a/o-lumbar-*.mp4` and `a/o-thoracic-*.mp4` come in `en`, `zh`, `ms` and `ta`. They play in Tradition x Technology on every home page and in the blog post on spinal orthotics. `tools/home/orthovideos.py` put them on the pages; the links are pinned to a commit, so after replacing a video update the commit in `m/*.json`, `mcsite.js` and the post. `tools/home/orthotics/` holds the scripts that draw them (`sim.py`, then `film.py`, then `words.py`).

## Animation in every blog post (owner's rule, 29 Dec 2026)

Every post opens with a moving joint (`pic`) and has a second animation inside the article: one of our videos, or a cartoon doctor (`move`, `at`). `tools/add_post.py` refuses a post without one.

Every new post also shows who prepared it, with a photo (`AUTHORS` in `tools/add_post.py`). Dr Disney and Dr Ayden take turns (both agreed, 29 Dec 2026).

## The owner's blog ideas (queue)

Dr Disney Seow sends blog ideas. Finished drafts wait in `queue/` as `NN-slug.json`, ideas not written yet are listed in `queue/ideas.md`. The daily post uses the queue first, one a day: `python3 tools/add_post.py --next` checks the first draft, posts it and takes it off the queue. A queued draft may hold our own videos from `a/`, pinned to a commit.

## After-hours WhatsApp (30 Dec 2026)

When all three clinics have finished for the day, and on public holidays, WhatsApp buttons go to 9692 9994 (WhatsApp Business). See `LATE`, `OPEN` and `HOL` in `mcsite.js`; change them together with the clinic hours.

## Exercise cartoons (30 Dec 2026)

`tools/home/exercises.py` (desk) and `exercises2.py` (neck, lower back) draw `a/ex-*.svg`: a man (`ex-NAME.svg`) and a woman (`ex-NAME-b.svg`). The owner asked for models here, not the doctors' faces.

## Scrollable spine on the classic home pages (29 Dec 2026)

The maroon section at the top of the classic home page has a 3D spine that visitors scroll or tap, from C1 to the tailbone (27 levels). Each level shows three symptoms, a body map and the organs its nerves connect to, in four languages. Wording lives in `tools/home/spinemap/sx.py` (English, body map, code) and `sxl.py` (Chinese, Malay, Tamil). After changing wording: `python3 tools/home/spinemap/golive.py 082e5287e486f3cd5012d77f744db691c3a7ad3b --again` rewrites `mcsite.js` and `m/ms-classic.json`, `m/ta-classic.json`. The pictures are `a/spine/*.webp`, linked to that commit. `spine.py`, `make.py`, `body.py` and `organs.py` draw them. Keep the line that says to see a doctor for organ problems.
