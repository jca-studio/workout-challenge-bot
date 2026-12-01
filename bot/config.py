"""Settings. Environment variables set the defaults for every server; each server can override most of
them with /settings (stored in the database and applied per server through `activate`)."""
import os
from zoneinfo import ZoneInfo


def _env(name: str, default: str) -> str:
    return os.environ.get(name, default).strip()


DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN", "")
DATABASE_PATH = _env("DATABASE_PATH", "data/challenge.db")

# All times (reminders, daily mission, weekly lock, standings) use this time zone.
TZ = ZoneInfo(_env("TIMEZONE", "America/New_York"))

REMINDER_HOUR = int(_env("REMINDER_HOUR", "18"))          # 6 p.m. reminder if you haven't checked in
MISSION_POST_HOUR = int(_env("MISSION_POST_HOUR", "3"))    # kickoff + daily mini mission (3 a.m.)
STANDINGS_HOUR = int(_env("STANDINGS_HOUR", "5"))          # final standings after the last day
ROUNDUP_HOUR = int(_env("ROUNDUP_HOUR", "5"))              # daily roundup of yesterday
SIGNUP_REMINDER_HOUR = int(_env("SIGNUP_REMINDER_HOUR", "10"))  # daily nudge while sign-ups are open
OVERVIEW_HOUR = int(_env("OVERVIEW_HOUR", "19"))           # what-to-expect post, the night before the start
GOAL_NUDGE_DAYS = int(_env("GOAL_NUDGE_DAYS", "3"))        # DM players without goals this many days before the deadline
# The day before the start: players vote teams or individual, and the commissioner makes the final call.
MODE_VOTE_HOUR = int(_env("MODE_VOTE_HOUR", "12"))         # vote post goes up
MODE_DECIDE_HOUR = int(_env("MODE_DECIDE_HOUR", "21"))     # nudge the commissioner if she hasn't picked
WARNING_HOUR = int(_env("WARNING_HOUR", "20"))             # removal warning, the night before the deadline
# At the deadline: remove players without 3 goals, and approve everyone else's goals automatically.
REMOVE_WITHOUT_GOALS = _env("REMOVE_WITHOUT_GOALS", "true").lower() == "true"
AUTO_APPROVE_AT_LOCK = _env("AUTO_APPROVE_AT_LOCK", "true").lower() == "true"
MISSION_WINDOW_HOURS = int(_env("MISSION_WINDOW_HOURS", "24"))

TEAM_MODE_MIN_PLAYERS = int(_env("TEAM_MODE_MIN_PLAYERS", "8"))
TEAM_NAMES = tuple(n.strip() for n in _env("TEAM_NAMES", "Team Hustle,Team Grind").split(","))[:2]
# With an odd number of players, compare teams by average per player so headcount can't win it.
TEAM_SCORE_AVERAGE = _env("TEAM_SCORE_AVERAGE", "true").lower() == "true"

# Photos: "optional" (encouraged, never required), "required" (every goal), or "per_goal"
# (optional by default; the commissioner turns it on goal by goal with /commish photo).
PHOTO_MODE = _env("PHOTO_MODE", "optional")

MISSION_WEEKLY_CAP = float(_env("MISSION_WEEKLY_CAP", "0"))  # most mini mission points per week; 0 = no cap
MIXUP_CHANCE = float(_env("MIXUP_CHANCE", "0.15"))  # about once a week

WINNER_ROLE_NAME = _env("WINNER_ROLE_NAME", "Challenge Champion")
TOP_SCORER_ROLE_NAME = _env("TOP_SCORER_ROLE_NAME", "Top Scorer")

# Winners get an emoji in front of their server nickname until the next challenge ends.
CROWN_NICKNAMES = _env("CROWN_NICKNAMES", "true").lower() == "true"
WINNER_EMOJI = _env("WINNER_EMOJI", "👑")
TOP_SCORER_EMOJI = _env("TOP_SCORER_EMOJI", "💎")

# Scoring weights (see the Game Rules doc)
PERFECT_WEEK_BONUS = float(_env("PERFECT_WEEK_BONUS", "1"))
TEAM_BONUS_PER_PLAYER = float(_env("TEAM_BONUS_PER_PLAYER", "1"))

# Who gets install alerts and can run /botstats. Defaults to the bot's owner in the Developer Portal.
OWNER_ID = int(_env("OWNER_ID", "0") or 0)

# The day each week starts. The week before stays open until LATE_NIGHT_GRACE_HOUR on that morning.
_DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
WEEK_START_WEEKDAY = _DAYS.index(_env("WEEK_START", "sunday").strip().lower())

# Photos posted between midnight and this hour can count for the day before, and each week stays open
# until this hour on the morning the next week starts, so late-night check-ins aren't lost.
LATE_NIGHT_GRACE_HOUR = int(_env("LATE_NIGHT_GRACE_HOUR", "3"))


# ---------- per-server settings ----------
# Each server can override these with /settings. The bot calls activate() with the server's overrides at
# the start of every command, button, message and scheduled run, and reads config.X as usual after that.
import contextvars as _cv
import sys as _sys
import types as _types


def _bool(v: str) -> bool:
    if str(v).strip().lower() not in ("true", "false", "yes", "no", "on", "off", "1", "0"):
        raise ValueError("use true or false")
    return str(v).strip().lower() in ("true", "yes", "on", "1")


def _hour(v: str) -> int:
    h = int(v)
    if not 0 <= h <= 23:
        raise ValueError("use an hour from 0 to 23")
    return h


def _teams(v: str) -> tuple:
    names = tuple(n.strip()[:40] for n in str(v).split(",") if n.strip())
    if len(names) != 2 or names[0].lower() == names[1].lower():
        raise ValueError("give two different team names, separated by a comma")
    return names


def _tz(v: str) -> ZoneInfo:
    try:
        return ZoneInfo(str(v).strip())
    except Exception:
        raise ValueError("use a time zone like America/Los_Angeles")


def _photo(v: str) -> str:
    if v not in ("optional", "required", "per_goal"):
        raise ValueError("use optional, required or per_goal")
    return v


def _weekday(v: str) -> int:
    try:
        return _DAYS.index(str(v).strip().lower())
    except ValueError:
        raise ValueError("use a day of the week, like sunday")


def _nonneg(v: str) -> float:
    f = float(v)
    if f < 0:
        raise ValueError("use 0 or more")
    return f


def _min_players(v: str) -> int:
    n = int(v)
    if n < 2:
        raise ValueError("use 2 or more")
    return n


# stored key -> (config attribute it sets, parser)
OVERRIDABLE = {
    "TIMEZONE": ("TZ", _tz),
    "TEAM_NAMES": ("TEAM_NAMES", _teams),
    "WEEK_START": ("WEEK_START_WEEKDAY", _weekday),
    "MISSION_POST_HOUR": ("MISSION_POST_HOUR", _hour),
    "ROUNDUP_HOUR": ("ROUNDUP_HOUR", _hour),
    "REMINDER_HOUR": ("REMINDER_HOUR", _hour),
    "STANDINGS_HOUR": ("STANDINGS_HOUR", _hour),
    "SIGNUP_REMINDER_HOUR": ("SIGNUP_REMINDER_HOUR", _hour),
    "OVERVIEW_HOUR": ("OVERVIEW_HOUR", _hour),
    "WARNING_HOUR": ("WARNING_HOUR", _hour),
    "MODE_VOTE_HOUR": ("MODE_VOTE_HOUR", _hour),
    "MODE_DECIDE_HOUR": ("MODE_DECIDE_HOUR", _hour),
    "LATE_NIGHT_GRACE_HOUR": ("LATE_NIGHT_GRACE_HOUR", _hour),
    "GOAL_NUDGE_DAYS": ("GOAL_NUDGE_DAYS", int),
    "TEAM_MODE_MIN_PLAYERS": ("TEAM_MODE_MIN_PLAYERS", _min_players),
    "TEAM_SCORE_AVERAGE": ("TEAM_SCORE_AVERAGE", _bool),
    "PHOTO_MODE": ("PHOTO_MODE", _photo),
    "MISSION_WEEKLY_CAP": ("MISSION_WEEKLY_CAP", _nonneg),
    "MIXUP_CHANCE": ("MIXUP_CHANCE", _nonneg),
    "PERFECT_WEEK_BONUS": ("PERFECT_WEEK_BONUS", _nonneg),
    "TEAM_BONUS_PER_PLAYER": ("TEAM_BONUS_PER_PLAYER", _nonneg),
    "REMOVE_WITHOUT_GOALS": ("REMOVE_WITHOUT_GOALS", _bool),
    "AUTO_APPROVE_AT_LOCK": ("AUTO_APPROVE_AT_LOCK", _bool),
    "CROWN_NICKNAMES": ("CROWN_NICKNAMES", _bool),
    "WINNER_ROLE_NAME": ("WINNER_ROLE_NAME", lambda v: str(v).strip()[:90]),
    "TOP_SCORER_ROLE_NAME": ("TOP_SCORER_ROLE_NAME", lambda v: str(v).strip()[:90]),
    "WINNER_EMOJI": ("WINNER_EMOJI", lambda v: str(v).strip()[:8]),
    "TOP_SCORER_EMOJI": ("TOP_SCORER_EMOJI", lambda v: str(v).strip()[:8]),
}


def parse_setting(key: str, value: str):
    """The config value for a stored setting; raises ValueError with a friendly message if it's invalid."""
    attr, parse = OVERRIDABLE[key]
    try:
        return attr, parse(value)
    except ValueError as e:
        msg = str(e)
        raise ValueError(msg if msg and not msg.startswith(("invalid literal", "could not convert")) else
                         "that doesn't look right")


def parse_overrides(raw: dict | None) -> dict:
    out = {}
    for key, value in (raw or {}).items():
        if key in OVERRIDABLE:
            try:
                attr, val = parse_setting(key, value)
                out[attr] = val
            except ValueError:
                pass  # a bad stored value falls back to the default
    return out


_active = _cv.ContextVar("server_settings", default=None)


def activate(parsed: dict | None):
    """Use these per-server values (from parse_overrides) for the rest of this task."""
    _active.set(parsed or None)


class _Config(_types.ModuleType):
    def __getattribute__(self, name):
        if name[:1].isupper():
            active = _active.get()
            if active and name in active:
                return active[name]
        return super().__getattribute__(name)


_sys.modules[__name__].__class__ = _Config
