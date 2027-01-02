# Daily reels for Instagram @cards_by_matthew
Goal: entertaining Pokemon card reels that get comments and follows. NOT about buying or selling cards. Three a day: 12:00, 15:00 and 18:00 Detroit time. Instagram posts scheduled reels by itself, so the computer only has to be on for a run now and then.

## Rules (Matt's)
- Real card photos only (cards.json lists every card that can be used). Nothing cartoony. First 3 seconds matter most. Every reel ends by asking for a comment.
- Voice = voice/ref.wav only. Music = beats/ only (free, CC0). Never use song lyrics, film clips, logos or other people's videos.
- **The AI label must stay ON** for every reel here (Instagram requires it for AI voices). The helpers refuse to schedule without it.
- Facts must be readable on the card. Open `cards/<card>.jpg` and read it before writing any claim, weight, height or quote. Never guess.
- Prices: only from the live eBay listing. Open `https://www.ebay.com/itm/<item>` and confirm it is still active and the price before a `keep` or `hilo` reel. Skip sold cards.
- No jokes about real people, groups, politics, drugs, sex or violence. Keep it family friendly.
- Never delete or edit anything already posted. Never message, comment, follow, or answer anyone. Never change the profile. Never use ads or boosts.
- Don't repeat an idea, or the same main card within 4 days (see log.json).

## Each run
1. `bash reels/setup.sh` (downloads the speech models, about 300 MB, once per session).
2. Read log.json. Work out the empty slots from tomorrow to 5 days ahead. Fill at most **4** slots, earliest first. If there are none, only do step 3 and stop.
3. Open the reels tab `https://www.instagram.com/cards_by_matthew/reels/` and read the view counts. Add one dated line to `views`. Make more of the styles that get the most views and fewer of the weakest.
4. Write a spec per reel in specs/ (copy the closest example below). Vary the style, beat, colors and background; don't use the same style twice in a day.
5. `python3 reels/make.py reels/specs/<key>.json test`, then LOOK at the printed jpg: no text cut off, covered or misspelled. `CHECK` lines: read what was heard; if a word is really wrong, reword the line (names can be a letter or two off, that is fine).
6. `... go` makes the video and `out/<key>.png`. A minute or so each. Never run more than 2 at once.
7. Commit and push `reels/out`, `reels/specs`, `reels/log.json` to main (`git pull --rebase` first). Delete out/*.png of reels already posted.
8. Send and schedule (below). Update log.json only after Instagram says "Your reel has been scheduled", then push again.

## Styles (spec examples in specs/)
| style | what | fields |
|---|---|---|
| tf | true or false, 3 answers + 1 left open | d0105-tf.json. claims max 32 characters or they hit the card. Top performer so far |
| badge | cards as coworkers / roommates / teachers ... 4 cards | d0106-roommates.json |
| keep | "Keep it or sell it?" episode | d0106-keep6.json. card needs `"angles": true` in cards.json; bump next_keep_episode |
| fine | zoom on the small print, 3 cards (old English cards only) | example-fine.json |
| hilo | higher or lower price game, 4 cards, 7 lines | example-hilo.json |
| rank | blind ranking, 5 cards, the last one lands on a funny slot | example-rank.json |
Beats: any name in beats/. Backgrounds: any name in bg/. Names are said better inside a sentence; write numbers as words ("forty bucks").

## Sending a video to Instagram (built-in browser on Matt's computer, signed in already)
Use spare tabs for 1-2 and one more tab for 3. If it asks for a sign-in or a human check, stop and tell Matt.
1. Tab on `https://www.ebay.com/str/cardsbymatthew`: run ig-load.js with KEY replaced. Wait 4 seconds, then call tabs_context.
2. Same tab is now on instagram.com/robots.txt: in the NEXT step run ig-store.js. It must answer the key and the size. (A script sent right after a tab changes site is refused once; just send it again.)
3. Other tab on `https://www.instagram.com/cards_by_matthew/`: run ig-post.js once.
4. Per reel, one browser_batch: `await __prep('KEY')` -> computer type the caption (don't click first; no line breaks) -> `await __sd(DAY)` -> computer key the hour as two digits with a space ("1 2", "0 3", "0 6") -> `__min()` -> key "0 0" -> `__rd()` and check it. If it says AM, run `__ap()` and press key "P" -> `await __go('Jan 7, 2027 Time 12 : 00 PM','First words of caption')`. It must answer "Your reel has been scheduled."
5. Before the next reel: `__x()`, two small screenshots (the page only moves when captured), then `__prep` again. Reloading the page removes the helpers.
If a step answers STOP, timeout or an error, take a screenshot, close it with `__x()` (choose Discard if asked) and try that reel once more. After a second failure leave it, and say so. If `__go` times out, first look at the scheduled list before trying again, so nothing posts twice.

Caption: one or two short sentences, a question, 👇, then 5 hashtags (#pokemon #pokemoncards #vintagepokemon #<card> #pokemontcg).
