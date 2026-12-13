# Changelog

Format: version (date, time UTC). Time spent. What changed. Why.

## 0.9.0 (2026-12-13, 02:55). About 10 minutes

- New **⏻ On** button: turns the TV on with Wake-on-LAN. The remote learns the TV's network ID when it connects.
- Needs the TV setting "Turn on via Wi‑Fi" (see the guide).
- Why: Atsu asked for a power-on button.

## 0.8.0 (2026-12-13, 01:10). About 15 minutes

- **▶ Watch on TV** replaces "Netflix on TV": opens the film on Netflix, **Disney+** or another app on your TV that has it included. Otherwise it says where to rent it.
- **Disney+** button (replaces "Browser"). **🧒 Kids (age 10 and under)** filter.
- Why: Atsu found Night at the Museum is on Disney+, and wants kid-friendly films easy to find.
- Disney+ jumping straight to the film is a best try. Tested here with a pretend TV and JustWatch answer.

## 0.7.0 (2026-12-13, 00:55). About 20 minutes

- **Netflix on TV** now jumps straight to the film. It looks up Netflix's number for the film on JustWatch (free). If the film is not on Netflix in the US, the remote says where it is instead.
- Why: Atsu tested Night at the Museum: Netflix opened but didn't go to the film.
- Tested here with a pretend JustWatch answer. JustWatch can't be reached from Claude's computer, so the real test is on your TV.

## 0.6.0 (2026-12-13, 00:50). About 10 minutes

- New **🖱️ TV pointer** touchpad under the remote: hold the mouse button and drag to move the TV pointer, click to click, mouse wheel to scroll.
- Why: Atsu wants to move the pointer on the TV, for example to choose a Netflix profile.
- Tested here with pretend mouse drags. Not tested on the real TV yet.

## 0.5.0 (2026-12-13, 00:35). About 15 minutes

- New **🔍 Find my TV automatically** button: no need to look up the TV address in the TV menus.
- Guide: clearer steps to find the address by hand if the button fails.
- Why: Atsu couldn't find the IP address in the TV menus.
- Tested here with a pretend LG TV answer. Not tested with the real TV yet.

## 0.4.0 (2026-12-12, 21:35). About 20 minutes

- Phone remote: `start-with-phone.bat` lets an Android phone on the same home Wi‑Fi open the remote in Chrome. A phone types a one-time PIN from the laptop once.
- The page now fits phone screens (big thumb buttons), and has an app icon for "Add to Home screen".
- Why: Atsu wants to use the remote from the phone, at home only.
- Tested here with an emulated Pixel 7: wrong PIN refused, right PIN lets the phone in, phone without PIN blocked. Not tested with the real TV yet.

## 0.3.1 (2026-12-12, 21:25). About 10 minutes

- Added a step-by-step guide: `docs/HOW-TO-USE.md` (setup, daily use, every button, fixing problems). Linked at the top of the README.
- Why: Atsu asked for usage steps in the repo.

## 0.3.0 (2026-12-12, 21:20). About 15 minutes

- New name: TV Remote (works with more brands later). Saved on GitHub.
- Folders rearranged so new functions are easy to add: one file per TV brand (`app/tvs/`), the page in `app/web/`, private files in `data/`.
- Why: Atsu wants history on GitHub and a flexible app.
- Same buttons as 0.2.0. Tested here without a TV.

## 0.2.0 (2026-12-12, 21:05). About 15 minutes

- Movie night: your 109 films inside the remote, with search, categories, "Not seen only", Pick tonight's film, Trailer on TV, Netflix on TV, Type title on TV.
- Why: Atsu chose "Movie night remote" to make the app unique.

## 0.1.0 (2026-12-12, 20:55). About 15 minutes

- First version: remote page with Off, Mute, Home, arrows, OK, Back, volume, play controls, and app buttons.
- Why: control the LG TV from the laptop.
