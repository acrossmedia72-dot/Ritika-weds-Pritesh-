# Ritika weds Pritesh — Wedding Invitation 💍

A single-page, mobile-first wedding invitation website for **10 February 2027**.

**Flow:** burgundy envelope with an "RP" wax seal → tap to open (flap lifts, golden glow, falling rose petals) →
Shubh Vivah hero inside a gold Mughal arch → family invitation → live countdown + "Save the date" (Google Calendar) →
festivities timeline (Haldi, Mehendi, Sangeet, Wedding, Reception) → venue with map & directions →
dress code colours per event → RSVP wax seal → RSVP form (sent to WhatsApp) → closing + share button.

## Edit the details
Open `index.html` and edit the `CONFIG` block near the top of the `<script>`:
- `brideParents` / `groomParents` — parents' names
- `weddingISO` — exact muhurat time (drives the countdown)
- `events` — each function's date, time, note, dress-code colours
- `venueName`, `venueAddress`, `mapsQuery`
- `whatsapp` — number that receives RSVPs, e.g. `919876543210`

## Background music (optional)
Put an MP3 at `assets/music.mp3`. It starts when the envelope is opened and a music button appears.

## Cinematic intro video (optional)
The envelope opening is fully coded (flaps part, golden light burst, glowing florals, white flash).
To use an AI-generated clip instead (e.g. from Veo), save it as `assets/intro.mp4` and set
`introVideo: "assets/intro.mp4"` in `CONFIG`. It plays when the seal is tapped, then flashes into the invite.

## Publish free
GitHub → repo **Settings → Pages** → Source: *Deploy from a branch* → pick the branch, folder `/ (root)`.
