"""Meeting excuse one-liner: build log.

Brief
-----
One English sentence, at most 20 words and 1-150 characters, that an
employee could actually say to their boss after completely forgetting an
important meeting. Humor first, then originality, then natural spoken
delivery. It must sound like words a real person would say out loud, not a
stand-up punchline. Specific concrete detail beats generic. Avoid overused
tropes (dog ate it, alarm did not go off, traffic, calendar did not sync,
was in another meeting, time zones) unless given a genuinely fresh twist.

Candidate draft (28 lines, by angle)
------------------------------------
Rehearsing instead of attending:
  1. I practiced my update in the mirror so many times I convinced myself
     I'd already given it.
  2. I rehearsed being concise so well I skipped the part where I showed up.
  3. I prepared an excuse for being late, polished it, and accidentally
     used up the meeting.
Honest confession:
  4. I told myself I'd join in five minutes, which in my house means
     after lunch.
  5. I answered your meeting invite with 'yes' and apparently considered
     that my contribution.
  6. I was waiting for the reminder, forgetting I am the person who sets
     reminders.
Calendar betrayal:
  7. My calendar said 'tentative,' so I treated the whole meeting like
     a rumor.
  8. I wrote 'meeting' on a sticky note, stuck it to my monitor, and
     admired it all morning.
  9. I kept refreshing the meeting link because I thought everyone else
     was late.
Preparation overshoot:
 10. I was so prepared I brought printed notes to the kitchen, then made
     coffee like the meeting was over.
 11. I fell asleep reading the pre-read, which is technically the most
     prepared I've ever been.
 12. I made tea for the meeting, drank both cups, and only then checked
     the time.
Wrong room / wrong day:
 13. I joined the wrong call and nodded supportively at strangers for
     twenty minutes.
 14. I waited outside the wrong meeting room, rehearsing an apology for
     being early.
 15. I thought the meeting was tomorrow because yesterday felt
     suspiciously like today.
 16. I drove to the office on my work-from-home day and sat in the car
     feeling productive.
Body betrayal:
 17. I set three alarms, snoozed all three with confidence, and woke up
     feeling weirdly well-rested.
 18. I got locked in the bathroom by a door handle that chose today to
     retire.
Technology:
 19. I put my phone on Do Not Disturb to focus, and it focused me right
     past you.
 20. I opened my laptop at nine, saw 47 tabs, and lost a fair fight.
 21. I muted myself to sneeze, then forgot meetings require unmuting and
     also attending.
Family / pet:
 22. My toddler hid my laptop charger in the laundry basket, and I took
     that as a sign.
 23. My cat sat on my keyboard and typed a resignation letter I had to
     talk her out of.
Deep-focus alibi:
 24. I was deep in the spreadsheet you asked for and surfaced three hours
     later, victorious and unemployed-adjacent.
 25. I was on mute in my head; I nodded along to an empty kitchen.
Getting ready / commute:
 26. I put on a blazer for the call, felt too formal, changed, and missed
     it entirely.
 27. I kept checking if the meeting had started, from a room it was never
     in.
 28. I thought Tuesday was doing a great impression of Monday, so I never
     checked.

Internal pairwise tournament
----------------------------
Judged on specificity, surprise, natural spoken delivery to a boss, and
single-sentence / 20-word fit. Generic lines lost immediately: the alarm
line (17) is a banned trope with only a garnish, the tab line (20) could
excuse anything, and the Tuesday line (28) is a written joke nobody says
to a boss. The spreadsheet line (24) died on "unemployed-adjacent" --
funny on paper, unsayable out loud. The cat line (23) is a pet trope and
does not explain forgetting. The wrong-call line (13) reached the
quarter-finals but lost because the brief is completely forgetting the
meeting, not attending a different one. The pre-read line (11) was a
semi-finalist: specific and honest, but admitting to falling asleep is a
harder sell to a boss and the "technically" makes it sound rehearsed.
The tentative/rumor line (7) and the invite-'yes' line (5) were clever
but read as crafted one-liners rather than speech. The sticky-note line
(8) and the two-cups-of-tea line (12) were concrete and sayable, but the
stakes felt small. The mirror-rehearsal line (1) won: it is a specific,
slightly-too-honest admission, it explains total forgetting (the brain
filed the task as done), and a boss can picture it instantly.

Revision 1 -- fresh challengers against the winner
--------------------------------------------------
New challengers were drafted against line 1:
  A. I rehearsed my update in the bathroom mirror until I genuinely
     thought I'd already delivered it.
  B. I practiced saying 'quick update from me' in the mirror and somehow
     counted that as attending.
  C. I rehearsed my update to my houseplant, got a great response, and
     forgot the actual meeting.
  D. I gave my update to the bathroom mirror, it went great, and I forgot
     you were the audience.
  E. I delivered my update to the bathroom mirror, nailed it, and forgot
     there was a second audience.
  F. I gave my whole update to the bathroom mirror and forgot you were
     supposed to hear it too.
What changed and why: "bathroom mirror" replaced the bare "mirror"
because the concrete room makes the scene picturable (A, D, E, F).
"Convinced myself I'd already given it" was dropped because it explains
the psychology instead of letting the boss feel it. Challenger D merged
the strongest new elements -- the bathroom mirror, the too-honest pride
of "it went great," and turning the ending toward the boss ("you were
the audience") -- which makes the apology land on the listener. E's
"second audience" was rejected as a written punchline that demotes the
boss; C's houseplant was rejected as whimsy a real employee would not
confess; B's quoted phrase slowed the sentence down.

Revision 2 -- compression and read-aloud pass
---------------------------------------------
D was read aloud against F. F is smoother but flatter: "supposed to hear
it too" trails off. D's three beats (gave it / it went great / forgot
you) match how a nervous employee actually talks, with natural pauses at
the commas. Compression attempts were tested and rejected: dropping "my"
("gave the update") lost the personal ownership; "it went really well"
added a word for no gain; "completely forgot" was redundant because the
whole sentence already admits total forgetting. Final line kept as D:
18 words, 91 characters, one sentence.
"""

import os

LINE = "I gave my update to the bathroom mirror, it went great, and I forgot you were the audience."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
