# Workout Challenge: the Discord bot

Runs the monthly accountability challenge inside Discord. Players join, set 3 goals, check in with photos, do daily mini missions, and the bot does all the scoring, reminders, standings and crowning.

- **Part 1** is one-time setup, about 30 minutes.
- **Part 2** is the monthly checklist for whoever is commissioner.

---

## Part 1: One-time setup

### 1. Create the bot in Discord

1. Go to https://discord.com/developers/applications and click **New Application**. Name it (e.g. "Challenge Bot").
2. Open the **Bot** tab:
   - Click **Reset Token**, then copy the token. This is your `DISCORD_TOKEN`. Treat it like a password.
   - Under **Privileged Gateway Intents**, turn on **Message Content Intent**. The bot needs it to see photos in the proof channel.
3. Open **OAuth2 → URL Generator**:
   - Scopes: `bot` and `applications.commands`
   - Bot permissions: View Channels, Send Messages, Embed Links, Attach Files, Read Message History, Add Reactions, Manage Roles, Manage Nicknames
4. Open the generated URL and add the bot to your server.
5. In **Server Settings → Roles**, drag the bot's role **above** the team and winner roles, and above everyone's roles, so it can hand out roles and add crowns to nicknames.
6. Optional: give the winner role a bright color in **Server Settings → Roles**, so winners' names show in that color in chat.

### 2. Put the code on GitHub

Create a private repo and upload this folder.

### 3. Host it on Railway (about $5/month)

1. Sign up at https://railway.com and choose the Hobby plan.
2. **New Project → Deploy from GitHub repo**, and pick the repo. Railway finds the `Dockerfile` on its own.
3. In the service, open **Variables** and add:
   - `DISCORD_TOKEN`: the token from step 1
   - `DATABASE_PATH`: `/data/challenge.db`
   - Anything else from `.env.example` you want to change
4. Right-click the service, choose **Attach Volume**, and set the mount path to `/data`. **Don't skip this.** Without it, all scores are wiped every time the bot restarts.
5. Deploy. The logs should say `Logged in as Challenge Bot`.

### 4. Connect it to your channels

In Discord, an admin runs:

```
/setup announce_channel:#challenge proof_channel:#proof mission_channel:#mini-missions commissioner_role:@Commissioner timezone:Pacific (Los Angeles)
```

This loads the 59 mini missions from `data/missions.csv`. Pick your group's time zone so reminders and daily posts land at the right local time (it defaults to Eastern). Then set your team names with `/settings set setting:Team names value:Team A, Team B`. The mission channel is optional; without it, missions post in the announce channel. The commissioner role is optional: anyone with Manage Server can already run commissioner commands.

---

## Part 2: Running a month (commissioner checklist)

| When | What to do |
| --- | --- |
| A week or so before | `/challenge open start:2026-12-01 end:2026-12-31 signup_deadline:2026-11-28` posts the sign-up with the full rules, the deadline, an **I'm in** button and a live list of who's in. The deadline is optional and defaults to the day before the start |
| Every day during sign-ups | At 10 a.m. the bot posts a reminder with a countdown, a link to the sign-up post, who's in, and who still needs goals (names show, nobody gets pinged). It stops when sign-ups close |
| During sign-ups | Players tap **I'm in**, then **Add my goals**, which opens one form for all 3 goals, each written like "Yoga, 3 days" or "Affirmations, every day" (`/goals set` opens the same form). Check who's missing with `/challenge status` |
| Last 3 days before the deadline | The bot DMs anyone signed up without 3 goals, once a day, with an **Add my goals** button |
| The night before the deadline | At 8 p.m. the bot posts a warning that pings anyone without 3 goals (and DMs them): goals by the deadline, or they're removed |
| The day before the start | At noon the bot posts the vote: how many are signed up, who they are, **Teams** and **Individual** buttons with a live tally, and a note that teams are picked at random. Only signed-up players can vote. The commissioner gets a DM with the tally and **Make it teams** / **Make it individual** buttons (or use `/challenge mode`), and a reminder at 9 p.m. if it's still open. To post the vote earlier, run `/challenge vote` |
| As soon as it's decided | When more than half of the signed-up players vote the same way, or the commissioner makes the call, voting closes and the bot posts the result with a countdown in hours to the start. If it's teams, it picks 2 random teams on the spot and lists them. Anyone who joins after that goes on the smaller team |
| The night before the start | At 7 p.m. the bot posts the overview by itself, including where the vote stands. To send it earlier, or by DM, run `/challenge overview` |
| At the deadline | Players without 3 goals are removed and DM'd and everyone else's goals are approved |
| Midnight before day one | If nothing was decided, the side with more votes wins (a tie or no votes goes by the player count) and teams are picked |
| Morning of day one | At 3 a.m. the bot posts the kickoff welcome (teams, what to do today, proof, feedback, commands), then the first mini mission |
| Anytime | `/challenge overview` posts a what-to-expect message in the announce channel (or `send_to: DM every player`): how it works, points, reminders and the daily schedule, commands, and everyone's goals |
| Before the deadline (optional) | `/goals all` shows everyone's goals. Goals are approved automatically at the deadline, so you only need this to review them |
| At the deadline | The bot closes sign-ups at midnight after the deadline day. `/challenge lock` closes them early. If fewer than 2 people have joined, sign-ups stay open until the start date |
| During the month | Nothing. The bot runs it |
| If something's wrong | `/commish add-checkin`, `/commish remove-checkin`, `/commish mission-points` |
| Repost a roundup | `/commish roundup` posts yesterday's roundup again with today's data (or pick a `day`) |
| Someone needs a nudge | `/commish warn` pings and DMs everyone without 3 goals right away ("by tonight" or "by tomorrow", depending on the deadline) |
| Someone drops out | Players can run `/challenge leave`. The commissioner can run `/commish remove` (type REMOVE to confirm). Either way her points stop counting and team averages are recalculated |
| After the last day | At 5 a.m. the bot posts final standings, hands out the winner roles and crowns the winners' nicknames |

**Team or individual:** a majority vote or the commissioner's call, whichever comes first, settles it right away. If neither happens by midnight, the side with more votes wins. If the vote is tied or nobody votes, 8 or more players makes teams and fewer is individual. To decide and make teams right away, use `/challenge lock mode:teams` or `mode:individual`.

### What the bot does on its own each day (in your server's time zone; times can be changed with `/settings`)

- **3 a.m.:** posts the day's mini mission in the mission channel, from that day's theme. About once a week it's a Random Mix-Up mission instead. Photos posted in the mission channel get a "Today's mini mission" button.
- **5 a.m.:** posts a daily roundup of yesterday in the announce channel: the leaderboard, plus each player's progress on each goal this week (✅ for each day she hit it, ⬜ for days still to go). Sunday's roundup is the week's final standings.
- **6 p.m.:** sends a DM reminder to anyone who hasn't checked in that day, with a button for each goal. Players with DMs off get pinged in the announce channel.
- **Saturday at midnight:** the week locks. Weeks run Sunday–Saturday (set `WEEK_START` to change).

---

## How players use it

- **Check in with a photo:** post it in the proof channel and tap which goal it's for. A button for today's mini mission shows up there too, plus **Mini mission + bonus** when the mission has a bonus. After each tap, the bot's reply changes to what you logged (with your progress for the week) and keeps only the buttons still open, so one photo can count for more than one thing.
- **Check in without a photo:** `/checkin`, or tap the button in the 6 p.m. reminder.
- **Log an earlier day:** `/checkin` and pick the day. This works until Saturday at midnight.
- **Late nights:** a photo posted before 3 a.m. offers buttons for yesterday as well as today, and each week stays open until 3 a.m. Sunday.
- **Dropping out:** `/challenge leave`.
- **Feedback:** `/feedback` sends the bot's developer a private note, with an option to stay anonymous.

- **Delete my data:** `/privacy delete-my-data` permanently deletes everything the bot stores about you, in every server.

**Privacy for admins:** `/privacy delete-server-data` (type the server name to confirm) deletes all of a server's data. The bot owner can delete by ID from a DM with the bot: `/owner-delete-user` and `/owner-delete-server`. Leaving a challenge deletes that challenge's goals, check-ins, mission results and votes for that person.

**Legal:** [Terms of Service](TERMS.md) · [Privacy Policy](PRIVACY.md)
- **Other commands:**
  - `/mystats` shows your week, with progress like ✅✅⬜
  - `/leaderboard` shows everyone's standings
  - `/mission today` shows today's mini mission
  - `/howtoplay` explains the rules

---

## Scoring (matches the Game Rules doc)

- **Goal points:** each goal is worth up to **1 point a week**. Hit your target for the full point, or get the share you hit (2 of 3 workouts = 0.67). Going past the target earns nothing extra. Everyone has 3 goals, so the max is 3 a week.
- **Perfect week:** hit all 3 goals and you get **+1 bonus point**, for a max of 4 a week.
- **Team bonus:** every player on a team has a perfect week, so the team gets **+1 point per player** that week.
- **Mini missions:** 0.25 (easy) or 0.5 (harder), open for 24 hours, no cap. They never count toward a perfect week.
- **Mission bonuses:** some missions pay more if you go further, like sharing a recipe (0.25) vs. making it and posting a photo (0.5 total). The bonus needs a photo: tap **Mini mission + bonus** on a proof photo, or `/mission done bonus:True` with a photo. Doing the bonus after the base mission raises it to the bonus total; it doesn't add on top.
- **Partial weeks:** in a short week at the start or end of the month, targets shrink to fit, rounding up.
- **Team scores:** compared by average per player, so a team with one extra player can't win on headcount.
- **Ties:** players or teams tied at the top share the win.

## Knowing who uses the bot

- **Alerts by DM:** the bot messages its owner (you, as set in the Developer Portal) when it's added to or removed from a server, when a server runs `/setup` for the first time, and when a server opens a challenge.
- **`/botstats`:** type it in your DMs with the bot (it doesn't appear in servers). It lists every server the bot is in, which ones are set up, which have a challenge running, how many players they have, and how many checked in during the past week.
- To send alerts to someone else, set `OWNER_ID` in Railway to their Discord user ID.
- The Developer Portal's **Install Count** shows a rough daily total too.

## Crowns

When a challenge ends, the winners get 👑 in front of their server nickname, and the top scorer gets 💎 ("👑💎 Jenna" if she's both). The crowns stay until the next challenge ends. Then the bot moves them to the new winners and puts everyone else's nickname back.

Discord doesn't let bots rename the server owner. If the owner wins, the bot says so in the channel and she adds the crown herself.

---

## Settings (per server)

Every server that adds the bot has its own settings: time zone, team names, schedule and rules. Admins (Manage Server) and commissioners change them in Discord:

- `/settings view` shows everything, with ✏️ next to anything this server changed.
- `/settings set` changes one setting. Start typing in **setting** to pick it, then type the **value**.
- `/settings reset` puts one setting (or all of them) back to the default.

| Setting | Default | Options |
| --- | --- | --- |
| Time zone | Eastern (`America/New_York`) | Any time zone, like `America/Los_Angeles` or `Europe/London` |
| Team names | Team Hustle vs Team Grind | Two names, separated by a comma |
| Week starts on | Sunday | Any day |
| Photo proof | optional | `optional` (encouraged, never required), `required` (every goal), `per_goal` (the commissioner picks with `/commish photo`) |
| Mini mission + kickoff hour | 3 a.m. | 0–23 |
| Daily roundup hour | 5 a.m. | 0–23 |
| Check-in reminder hour | 6 p.m. | 0–23 |
| Final standings hour | 5 a.m. | 0–23 |
| Sign-up reminder hour | 10 a.m. | 0–23 |
| Night-before overview hour | 7 p.m. | 0–23 |
| Missing-goals warning hour | 8 p.m. | 0–23 |
| Teams-or-solo vote hour | noon | 0–23 |
| Commissioner vote reminder hour | 9 p.m. | 0–23 |
| Late-night grace | 3 a.m. | Until this hour, photos can count for the day before |
| Players needed for teams (if the vote ties) | 8 | 2 or more |
| Compare teams by average per player | on | `true` or `false` |
| Perfect week bonus points | 1 | 0 or more |
| Team perfect week bonus (per player) | 1 | 0 or more |
| Mini mission points cap per week | 0 (no cap) | 0 or more |
| Random Mix-Up mission chance | 0.15 (about once a week) | 0 to 1 |
| Days before the deadline to DM players without goals | 3 | Any number |
| Remove players without 3 goals at the deadline | on | `true` or `false` |
| Approve goals automatically at the deadline | on | `true` or `false` |
| Crown winners' nicknames | on | `true` or `false` |
| Winner / top scorer role names | Challenge Champion / Top Scorer | Any role name |
| Winner / top scorer emoji | 👑 / 💎 | Any emoji |

**For whoever hosts the bot:** the same names as environment variables in Railway (`TIMEZONE`, `TEAM_NAMES`, `ROUNDUP_HOUR`, …) set the defaults for servers that haven't changed a setting. Servers that were set up before per-server settings existed kept the values they had at the upgrade (including their original team names), so changing Railway variables no longer affects them.

## Updating the mini missions

1. Edit the Mini Mission Bank sheet and download it as CSV. It needs the columns Day, Mission and Points.
2. Run `/missions import` and attach the file. This replaces the whole bank.
3. To give a mission a bonus, write it in the Mission text like this: `Share a healthy recipe (bonus: 0.5 total if you make it and post a photo)`. The bot reads the bonus total from that and offers the bonus button.
4. To add a single mission, use `/missions add`. To go back to the built-in list, use `/missions reset`. `/missions count` shows how many each day has.

## For whoever maintains the code

```
pip install -r requirements.txt pytest
python -m pytest                 # 102 tests, including a simulated month
python sim/simulate.py           # full season, hour by hour, 14 player personas; writes sim/transcript.md
DISCORD_TOKEN=... python -m bot.main
```

What's in each file:

- `bot/scoring.py`: the rules, kept separate from Discord and the database
- `bot/game.py`: connects the rules to the data
- `bot/db.py`: SQLite storage
- `bot/main.py`: the Discord commands and the daily schedule
