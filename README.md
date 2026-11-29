# Lean Daily

A phone-first web app for losing weight: a daily calorie target, food log, water, home workouts with a timer, voice coach and moving pictures of every move, and a big tap counter for reps. You can talk to it, and Siri can use it. Everything is stored on the phone. No account, no server.

Live site: https://sehreen22khan.github.io/Lean-Daily/

## Talk to it

Tap the green mic and talk normally. For example:

- "Add a glass of water", "I drank 3 glasses"
- "I had 2 rotis and daal", "Half a cup of rice", "Chicken shawarma 450 calories"
- "Add 20 squats", "Switch to push-ups", "One more", "Set the target to 30"
- "Start today's workout". During a workout: "pause", "resume", "skip", "finish"
- "Start the kettlebell workout" (one kettlebell, about 23 minutes; the coach tells you when to switch arms)
- "How do I do a burpee?", "Show me goblet squats" (opens a moving picture of the move and a tip)
- "I walked for 30 minutes"
- "My weight is 78.5", "I weigh 172 pounds"
- "How am I doing?", "How many calories are left?"
- "Undo"

On the counter, turn on **Count out loud** and count your reps out loud. In a workout, the mic button at the top lets you say "pause" or "skip" without touching the phone.

If a browser can't do speech, the mic sheet has a text box. The phone keyboard's own dictation mic works there too.

## Workout pictures

Every move has a small moving figure that shows how to do it. Tap a move on a workout card (or on Today's workout) to see it large, with a tip and which workouts use it. During a workout the timer shows the current move, and during rests it shows the next one. If the phone has Reduce Motion turned on, the figures stand still.

The figures are drawn by code in `index.html` (search for `MOVES`): each move is a few key poses, and the app moves smoothly between them. No image files are needed, so they work offline.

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
