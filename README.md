# macquarie-site

Files for www.macquariechiropractic.com. Squarespace loads `mcsite.js`, which draws the pages; `p/` holds the photos and `a/` the blog animations.

`posts/` holds the daily blog posts, newest first in `index.json`. Add one with `python3 tools/add_post.py draft.json`. Each post opens at `/blog?a=slug` and `/zh/blog?a=slug`.

Do not delete or rename these files, and keep this repository public, or the website falls back to the old Squarespace pages.

The home page takes turns by day (Singapore time): the animated one in `m/en.json` and `m/zh.json`, then the classic one inside `mcsite.js`. Add `?look=animated` or `?look=classic` to see either one. The caricatures of Dr Disney and Dr Ayden swap at random hours; `?mini=disney` or `?mini=ayden` shows one. If the animated page can't load, the classic one shows.
