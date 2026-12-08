# Lean Daily

A phone-first web app for losing weight: a daily calorie target, food log, water, 21 home workouts, a workout builder and 100 exercises with a timer, voice coach and moving pictures of every move, and a big tap counter for reps. You can talk to it, and Siri can use it. Everything is stored on the phone. No account, no server.

Live site: https://sehreen22khan.github.io/Lean-Daily/

## Talk to it

Tap the green mic and talk normally. For example:

- "Add a glass of water", "I drank 3 glasses"
- "I had 2 rotis and daal", "Half a cup of rice", "Chicken shawarma 450 calories"
- "A plate of chicken biryani", "A bowl of nihari and 2 naan", "2 seekh kebabs and a raita" (a plate is about 2 cups, a bowl about 1½)
- "Search for Lays masala" (opens the food search)
- "Add 20 squats", "Switch to push-ups", "One more", "Set the target to 30"
- "Start today's workout". During a workout: "pause", "resume", "skip", "finish"
- "Start the kettlebell workout" (one kettlebell, about 23 minutes; the coach tells you when to switch arms)
- "Start the stretch routine", "Start the core workout", "Start calisthenics"
- "Start the chair exercises", "Start the balance workout", "Start exercises for back pain", "Start kegels"
- "Show me kettlebell workouts", "Show me chair and wall exercises", "Show me all workouts"
- "Build a 30 minute workout with a kettlebell and a pull-up bar", "Make me a core workout", "Start my workout"
- "Start side plank", "Start kettlebell swings" (a quick set of one exercise)
- "How do I do a burpee?", "What is a dead bug?", "Show me goblet squats" (opens a moving picture of the move and a tip)
- "Show me the exercises" (opens the exercise library)
- "I walked for 30 minutes"
- "My weight is 78.5", "I weigh 172 pounds"
- "How am I doing?", "How many calories are left?"
- "Undo"

On the counter, turn on **Count out loud** and count your reps out loud. In a workout, the mic button at the top lets you control the timer without touching the phone. The line under the clock shows what it heard.

Workout commands only count when you **say them on their own**, after a short pause: "skip" or "next exercise", "pause" or "stop", "resume", "continue" or "keep going", and "finish workout". "Okay" and "please" are fine ("okay skip please"). Anything said as part of a longer sentence is ignored, in any language: talking to family or on the phone ("wait, I need to stop by the shop next week") does nothing. Each command acts once, so "skip skip" skips one exercise. The app never reacts to the coach's own voice.

iPhone and iPad stop listening after each phrase and whenever the app speaks, so hands-free starts a fresh listening session after every command, after the coach talks, and when things go quiet. If the phone ever refuses to restart the mic on its own, the mic button pulses and the screen says **Tap the mic to keep listening**. One tap carries on.

If a browser can't do speech, the mic sheet has a text box. The phone keyboard's own dictation mic works there too.

## Food: dishes, products and your own recipes

The **Add food** card on the Food tab searches everything at once:

- **356 dishes and everyday foods** with calories for a typical serving: breakfasts (halwa puri, parathas, nihari), breads, rice (biryanis, pulaos, mandi), curries (karahis, kormas, haleem, paya), daal and sabzi, BBQ and kebabs, street food (chaat, gol gappay, shawarma, rolls), fast food, Chinese and international, sweets (gulab jamun, kheer, jalebi), drinks, fruits and nuts, dairy, and sides. Pro shows protein, carbs and fat for each. Pick a group (Curries, Sweets…) to browse.
- **Packaged products from Pakistan, Canada, the USA and India**, with calories from the label: about 590 sold in Pakistan (Peek Freans, Bisconni, Walls, Dawn, Shan, Shangrila, Nestlé…), plus up to 5,000 of the most-scanned products in each of Canada, the USA and India. You get Pakistan plus the country your phone is in (its time zone, else its language region); pick any mix in **Settings › Packaged products**. With more than one country picked, each product shows where it's from. Only the picked countries are downloaded, once, then they work offline.
- **Online search** for anything else. Tap **Search online** to look it up on [Open Food Facts](https://openfoodfacts.org), the free product database most calorie apps use. You can also type the number under a barcode. Products you log from there are saved under Your foods.
- **Your own recipes:** tap **+ Recipe**, add the ingredients with amounts (about 80 to choose from: chicken, mutton, oil, ghee, atta, rice, daal, vegetables…), and say how many servings it makes. It works out the calories per serving and saves it under Your recipes, and voice knows it by name.

Tap a dish or product to choose how much (½ to 3 servings, or grams for products), then **Log it**. Spellings don't matter for voice: kebab or kabab, qorma or korma, karhai or karahi, dal or daal.

Alcohol, pork and baby formula are left out of the product lists and the online results: by category and ingredient where Open Food Facts has them, and by name (so root beer, ginger ale, baby spinach and chicken salami stay).

**New products:** online search is always current. When a product launches, it shows up as soon as anyone adds it to Open Food Facts (their free app scans the barcode and label in a minute, so you can add missing ones yourself). The built-in lists are `products.json` (Pakistan), `products-ca.json`, `products-us.json` and `products-in.json`. To refresh them with everything added since, run `python3 tools/build_products.py` (or name countries: `python3 tools/build_products.py ca us`) and commit the new files. The app picks them up automatically, with no app update needed.

Product data © Open Food Facts contributors, under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/). The `products*.json` files are derived databases under the same licence.

## Workouts and exercises

The Workouts tab has two parts.

**Workouts** are ready-made routines with a timer and voice coach:

| Workout | Level | About | Needs |
|---|---|---|---|
| Beginner Fat Burn | Easy | 16 min | nothing |
| No-Jump Cardio | Easy | 16 min | nothing (no jumping, kind to knees and neighbours) |
| Home HIIT | Hard | 18 min | nothing |
| Cardio Burn | Hard | 17 min | nothing (lots of jumping) |
| Lower Body & Core | Medium | 18 min | nothing |
| Glutes & Legs | Medium | 21 min | a wall |
| Core Strength | Medium | 20 min | nothing |
| Upper Body | Medium | 20 min | a sturdy chair and a doorframe |
| Calisthenics Basics | Medium | 23 min | a pull-up bar, or a doorframe instead |
| Kettlebell Strength | Medium | 23 min | 1 kettlebell |
| Kettlebell Full Body | Hard | 24 min | 1 kettlebell |
| Stretch & Mobility | Easy | 10 min | nothing |
| Chair Exercises | Easy | 14 min | a sturdy chair (good for older adults) |
| Balance & Strength | Easy | 19 min | a sturdy chair (falls prevention) |
| Back Care | Easy | 8 min | a mat or bed |
| Pelvic Floor (Kegels) | Easy | 6 min | nothing; try it 3 times a day |
| Wall Workout | Easy | 14 min | a wall |
| Stair Workout | Medium | 22 min | stairs or a sturdy step |
| Pull-up Bar | Hard | 20 min | a pull-up bar |
| Skipping Rope Cardio | Hard | 16 min | a skipping rope (or just hop) |

**Equipment:** the Equipment card on the Workouts tab filters by what you have. Pick one or more (No equipment, Chair, Wall, Stairs, Doorframe, Pull-up bar, Kettlebell, Skipping rope) to see the workouts for any of them. Each card shows what it needs. The choice is remembered, and it filters the exercise library too.

**Build a workout:** pick your equipment and what to work on (both allow several choices: full body, cardio, legs and glutes, upper body, core, or gentle), then a length (10 to 45 minutes) and a level. The app puts together a workout from the exercises you can do with that equipment, with a warm-up and cool-down. If you have a kettlebell, it uses it for about half the moves. Tap **Shuffle** for different moves, **Start** to begin, or **Save** to keep it under **My workouts**.
| Brisk Walk 30 | Easy | 30 min | somewhere to walk |

**Exercises** is a library of 100 moves in seven groups: cardio, legs and glutes, upper body, core, stretches, seniors and physio, and kettlebell. Search it, or pick one or more groups and pieces of equipment (for example Core + Legs with a pull-up bar). Tap any exercise to see a large moving picture, a form tip, what you need, and which workouts use it. From there you can start a quick set of just that exercise (for example 3 × 40 seconds with rests), or tap **Count reps** to count it on the counter.

The stretches are everyday stretches. There's no yoga or sun salutation, and no poses that resemble sajdah.

**Seniors & physio** has the gentle exercises physiotherapists commonly give older adults: chair exercises (sit to stand, seated marching, knee extensions, ankle pumps), balance work with a chair for support (one-leg stand, heel-to-toe walk, toe raises, mini squats), back care lying down (pelvic tilts, knee to chest, heel slides) and posture (chin tucks, shoulder squeezes). It also has **Kegel** exercises for the pelvic floor. During Kegel holds a dot on the picture grows and shrinks to pace you, and the coach says "squeeze and hold" and "relax" every 5 seconds. The tips include safety notes. They're general guidance, not a replacement for a physiotherapist.

Every move has a small moving figure. During a workout the timer shows the current move, and during rests it shows the next one. If the phone has Reduce Motion turned on, the figures stand still.

The figures are drawn by code in `index.html` (search for `MOVES`): each move is a few key poses, and the app moves smoothly between them. No image files are needed, so they work offline. The exercise list, groups and equipment are in `EXERCISES`, the tips in `CUES`, and the workouts in `PLANS`.

## iPad and landscape

On an iPad, or a phone turned sideways, the tabs move to a rail on the left. On wide screens like an iPad in landscape the app uses two columns. During a workout the clock sits beside the exercise.

**Keep the screen on** (Settings › Screen) stops the screen dimming while Lean Daily is open, which is handy with an iPad on a stand. It's on by default for tablets and off for phones, to save battery. During a workout the screen always stays on.

## Siri (iPhone)

Any link with `?cmd=` runs that command when it opens, for example
`https://sehreen22khan.github.io/Lean-Daily/?cmd=add+a+glass+of+water`.
Siri Shortcuts use this. In the Shortcuts app, build a shortcut named **Lean Daily** with these actions:

1. **Dictate Text**
2. **URL Encode**
3. **Text**: `https://sehreen22khan.github.io/Lean-Daily/?cmd=` followed by the *URL Encoded Text* variable
4. **Open URLs**

Then say "Hey Siri, Lean Daily" and tell it what to log. The app has the same steps with copy buttons, plus one-phrase shortcuts like "Log water": Settings › Siri & voice commands.

Siri opens the link in Safari. iPhone keeps Safari's data separate from Home Screen apps, so if you log with Siri, use Lean Daily in Safari. Settings › Copy backup / Restore backup moves your data between them.

## Lean Daily Pro

Everything above stays free. Pro adds:

- **A personal 7-day meal plan** of desi food that fits each person's calorie target, with Everything, Veg + eggs or Vegetarian options. You can swap any meal, log a whole meal in one tap (or say "log my lunch"), and get a grocery list for the week.
- **Protein, carbs and fat** for every food, with a daily protein goal.

Pro is sold monthly or yearly. Each purchase gets an unlock code that works until a set date, so people renew to keep it.

### Selling Pro

1. On your phone, open [codes.html](https://sehreen22khan.github.io/Lean-Daily/codes.html) (the code maker) and tap **Create my key**.
2. Copy your **secret key** and save it somewhere private, like a password manager. Anyone who has it can make codes, so never share it. If Safari clears the page, restore from this backup.
3. Copy your **public key** into `CONFIG.pro.keys` in `index.html`, or send it to Claude. It's safe to share. The code maker then shows "The app trusts this key".
4. In `CONFIG.pro`, set your currency, monthly and yearly prices (they stay hidden while they are 0), WhatsApp number, and card payment links.
5. When someone pays, open the code maker, enter their name, pick 1 month or 1 year, and tap **Make code**. Send the message it writes on WhatsApp. The link unlocks Pro in one tap. The code in the message is for iPhone Home Screen users, who paste it in Settings.
6. The **Customers** list shows whose Pro ends soon, with **Remind** and **Renew** buttons. Renewals start the day after the old code ends.

**Card payments:** make a monthly and a yearly payment link in Stripe, Lemon Squeezy or Gumroad, and set the page people see after paying to `https://sehreen22khan.github.io/Lean-Daily/?pro=thanks`. That page asks them to send their receipt on WhatsApp, and you reply with a code. Lemon Squeezy and Gumroad handle sales tax and VAT for you; with Stripe that's your job.

**What codes can and can't do:** codes can't be made up or edited, and each one shows the buyer's name in the app, which discourages sharing. The app has no server, though, so someone technical could change their own copy to skip the check. Unlocking automatically after a card payment would need a small server, for example a free Cloudflare Worker that receives the payment notice and emails a code.

## Updates

When a new version is published, the open app shows an **Update available** card. Tap **Update** to load it. This matters for the Home Screen app on iPhone, which has no reload button. The card never interrupts a running workout.

After the first visit the app also works offline.

## Editing

Change the `CONFIG` block at the top of the script in `index.html`: app name, WhatsApp channel and group links, daily water goal, daily active-minutes goal, and the `pro` settings (see Selling Pro). Commit to `main` and GitHub Pages publishes it in a minute or two. People using the app then see the update card.
