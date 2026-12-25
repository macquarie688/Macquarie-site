# macquarie-site

Files for www.macquariechiropractic.com. Squarespace loads `mcsite.js`, which draws the pages; `p/` holds the photos and `a/` the blog animations.

`posts/` holds the daily blog posts, newest first in `index.json`. Add one with `python3 tools/add_post.py draft.json`. Each post opens at `/blog?a=slug` and `/zh/blog?a=slug`.

Do not delete or rename these files, and keep this repository public, or the website falls back to the old Squarespace pages.
