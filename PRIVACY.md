# Workout Challenge Privacy Policy

*Last updated: December 1, 2026*

Workout Challenge is a Discord application developed by JCA Studio. It helps communities organize fitness, wellness, and personal accountability challenges inside Discord.

This Privacy Policy explains what information the app collects and stores, how that information is used, and how to request its deletion.

## Information we collect

The app stores information necessary to operate challenges within your Discord server.

**Discord identifiers**
- User IDs
- Server IDs
- Channel and role IDs used for app configuration

**Challenge information**
- Challenge names and dates
- Player registrations and team assignments
- Votes on team or individual competition
- Personal goals and weekly targets
- Check-in dates, progress, and points earned
- Mini mission participation and results
- Challenge standings and winner recognition

**Photos and attachments**

When a participant posts a photo for a check-in, the app may store a link to the Discord attachment.

Photos remain hosted by Discord. The app does not separately download or store copies of those images.

**Server settings**

The app stores configuration selected by server administrators, including time zones, team names, schedules, challenge rules, and mini mission lists.

**Nicknames**

If winner recognition is enabled, the app saves the participant's previous server nickname so it can restore it when appropriate.

## How the app accesses messages

The app reads messages in designated proof and mini mission channels to detect photo attachments and offer check-in options.

It does not store the text of those messages in its database.

## Feedback and operational alerts

When you submit feedback using `/feedback`, your message is sent to the app's developer through Discord direct messages.

Your identity is included unless you select the anonymous feedback option. Feedback is not stored in the app's challenge database.

The developer may also receive operational notifications when the app is installed or removed, when a server completes setup or opens a challenge, and when participants leave a challenge.

These notifications may include server names or participant identifiers.

The developer can access limited server and challenge activity statistics to monitor the app's operation.

## How information is used

Information is used to operate, maintain, and troubleshoot the app, including:

- Managing challenges and registrations
- Tracking goals, check-ins, and points
- Assigning teams and calculating standings
- Sending reminders and daily summaries
- Managing winner roles and nicknames
- Providing support and resolving technical issues

We do not sell user information or share it with advertisers.

## Sensitive information

The app is intended for general fitness, wellness, and accountability challenges, not medical tracking.

Please do not submit medical diagnoses, medical records, or other sensitive health information through goals, check-ins, photographs, or feedback.

Participants control the goals and content they choose to share within their Discord communities.

## Where information is stored

Challenge information is stored in a SQLite database hosted through Railway in the United States.

Hosting logs may contain Discord identifiers and technical error information used for troubleshooting.

Photos and messages shared in Discord remain subject to Discord's own data handling practices.

## How long information is kept

Challenge information is retained to support ongoing challenges, historical standings, and previous results until it is deleted.

When a participant leaves or is removed from a challenge, their goals, check-ins, mini mission results and votes for that challenge are deleted. Their information from other challenges stays until they delete it.

Removing the app from a server does not delete that server's stored information. Users and server administrators can delete it as described below.

## Deleting your information

**Delete your own data:** run `/privacy delete-my-data` in any server with the app, or in a direct message with it. After you confirm, everything the app stores about you is deleted right away, in every server: goals, check-ins, photo links, mini mission results, points, votes, challenge history and saved nicknames. If you're in a challenge, you're removed from it and scores are recalculated without you.

**Delete a server's data:** a server administrator (Manage Server) can run `/privacy delete-server-data` and type the server's name to confirm. This deletes all of that server's challenges, players, goals, check-ins, scores, mini missions and settings.

Both are permanent and can't be undone.

**Ask the developer instead:** use `/feedback` to contact the developer privately.

If you cannot access the bot, you may open a GitHub issue requesting a private way to contact the developer:

https://github.com/jca-studio/workout-challenge-bot/issues

Do not publish Discord identifiers, personal goals, medical information, or other sensitive details in public GitHub issues.

Requests sent to the developer will be reviewed and handled within 30 days, subject to any applicable legal or technical requirements.

Backup copies of the database, if any, may keep deleted information until those backups expire.

`/feedback` messages are delivered as Discord direct messages to the developer and are not removed by these commands. Ask the developer to delete them.

Deleting information from the app does not automatically remove messages or photographs previously posted to Discord.

## Children

The app is intended for adults and is not directed at children.

Users must meet Discord's minimum age requirements, including any higher age requirement applicable in their location.

## Changes to this policy

We may update this Privacy Policy as the app evolves.

The date at the top will reflect the latest revision. Material changes may also be announced through the app or its GitHub repository.

## Contact

For support, privacy questions, or deletion requests:

https://github.com/jca-studio/workout-challenge-bot/issues

Please do not include personal or sensitive information in public issues.