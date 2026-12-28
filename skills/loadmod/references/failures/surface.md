# Known failures: /loadmod surface

Mistakes from blind tests against the same assistant without this skill, and what to do instead. Add your own as you find them.

- Built a new canvas for a bulk price change when the product already had a products table that could show it. The reply without the skill used the real table and was preferred.
- Left rows with a warning (already discounted, below cost) included by default, under a button that changed all of them.
- Showed a refund with no sign that it is final, no guard against a second one and nothing for an unknown result.
- Kept the question of what the request means (new price or sale price) for the closing decisions, so the owner would approve something ambiguous.
- Said that "top four" needs criteria, but not how the four are picked meanwhile.
- Dropped a row a colleague had changed during a review without telling the person.
