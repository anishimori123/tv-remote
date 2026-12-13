# How to use TV Remote · Movie Night

Simple steps, one action per step. You do Part A only once.

---

## Part A: First-time setup (about 10 minutes, free)

### A1. Install Python
Python is the language the app is written in. Your laptop needs it to run the app.

1. Click the **Start** button (Windows logo, bottom left).
2. Type `Microsoft Store` and press **Enter**.
3. In the Store's search box at the top, type `Python 3.13` and press **Enter**.
4. Click **Python 3.13** (by Python Software Foundation).
5. Click **Get** (or **Install**).
6. ✅ Success: the button changes to **Open**.

### A2. Get the app onto your laptop
If you already have the folder **Documents\tv-remote**, skip to A3.

1. Open https://github.com/anishimori123/tv-remote
2. Click the green **Code** button, then **Download ZIP**.
3. Open your **Downloads** folder, right-click the ZIP, and click **Extract All…**.
4. Move the extracted folder into **Documents** and name it `tv-remote`.

### A3. Your TV's address (now automatic)
You don't need to look for it any more. In step A4 you press **🔍 Find my TV automatically**.

Only if that button finds nothing, see "Find the TV address by hand" in Part C.

### A4. Connect the laptop to the TV
1. Make sure the laptop and TV are on the **same home Wi‑Fi**.
2. Open **Documents** > **tv-remote**.
3. Double-click **start.bat**.
   - If Windows shows "Windows protected your PC", click **More info**, then **Run anyway**. (This appears because the file is new to your PC.)
4. A black window opens. The first time it says "setting up" for about 1 minute. **Keep this window open** while you use the remote.
5. Your browser opens the remote page.
6. Make sure the TV is **on**. Click **🔍 Find my TV automatically**. After about 3 seconds the TV address appears in the box.
7. Click **🔊 Vol +**.
8. **Look at the TV.** A pop-up asks to allow this device. Press **Accept** with the TV remote.
9. ✅ Success: the TV volume goes up. You will not see the pop-up again.

---

## Part B: Every time you want to use it

1. Turn on the TV with its own remote.
2. Double-click **start.bat** in **Documents\tv-remote**.
3. Use the remote page in your browser.
4. When finished, close the black window.

### Remote buttons
| Button | What it does |
|---|---|
| ⏻ On | Turns the TV on (needs the setting below, once) |
| ⏻ Off | Turns the TV off |
| 🔇 Mute, 🔉 🔊 | Sound |
| ▲ ▼ ◀ ▶, OK, ↩ Back, 🏠 Home | Same as the TV remote |
| ⏪ ▶/⏸ ⏩ | Rewind, play/pause, fast forward |
| Netflix, YouTube, Disney+ | Opens that app on the TV |
| 🎬 Open my movies list on the TV | Opens your movies page in the TV's web browser |

### Let the remote turn the TV on (once)
1. On the TV remote, press ⚙️ **Settings** > **All Settings** > **General** > **Devices** > **External Devices**.
2. Open **TV On With Mobile** and switch on **Turn on via Wi‑Fi**. (Names can differ a little: look for "TV On With Mobile" or "Mobile TV On".)
3. With the TV on, press any button on the remote page once, so it learns the TV's network ID.
4. ✅ Test: **⏻ Off**, wait 10 seconds, then **⏻ On**.

### TV pointer (touchpad)
Under the remote buttons there is a box with a gold dashed border:
- **Hold the mouse button and drag** inside it to move the pointer on the TV.
- **Click** inside it to click on the TV (for example, to choose a Netflix profile).
- **Mouse wheel** inside it scrolls.

Keyboard shortcuts: arrow keys move, **Enter** = OK, **Backspace** = Back.

### Movie night (right side of the page)
1. Type in **Search**, choose a **category**, tick **Not seen only**, or tick **🧒 Kids** (films for age 10 and under).
2. Click **🎲 Pick tonight's film** for a random choice. Its name pops up on the TV.
3. On a film, click:
   - **🎞 Trailer**: YouTube opens on the TV and searches for the trailer.
   - **▶ Watch on TV**: opens the film on Netflix, Disney+ or another app on your TV that has it. Choose your profile if asked. If no app has it, the message at the top says where to rent it.
   - **⌨ Type title on TV**: first open the **search box** in Netflix with the TV remote, then click this. The film name is typed for you.

💲 Netflix and Disney+ need subscriptions. Most films on YouTube cost money to rent or buy.

---

## Part C: If something goes wrong

| What you see | What to do |
|---|---|
| "Python was not found" | Do step A1 again, then restart the laptop |
| "No TV address yet" | Click **🔍 Find my TV automatically** |
| "No LG TV found" | Turn the TV on, check the laptop and TV use the same Wi‑Fi, and try again. Still nothing? Find the address by hand (below) |
| "Failed to connect" or "Timed out" | Check the TV is on and on the same Wi‑Fi. The TV address can change after a router restart: click **🔍 Find my TV** again |
| No pop-up on the TV | Click a button again and look at the TV within 30 seconds |
| You pressed **Decline** by mistake | Open the `data` folder, delete `tv_config.json`, and start from A4 step 6 |
| "The remote program is not running" | The black window was closed. Double-click **start.bat** again |
| Trailer button only opens YouTube | Search on the TV yourself, and tell Claude so it can be improved |

### Find the TV address by hand (only if the automatic button fails)
LG changes menu names between TV models, so try these in order:
1. On the TV remote press ⚙️ **Settings**, then **All Settings** (the last item, at the bottom of the list).
2. Open **General**, then **Network** (on some TVs **Network** is its own item at the top level).
3. Open **Wi‑Fi Connection**. Choose your Wi‑Fi name (the one with a ✓), or **Advanced Wi‑Fi Settings**.
4. Look for **IP Address**: four numbers with dots, like `192.168.1.25`.

Other ways: your router's app or web page lists connected devices (look for "LG" or "webOS TV"). Or ask Claude to find it from the laptop.

---

## Part D: Use your Android phone as the remote

Works only at home, on the same Wi‑Fi as the laptop. The laptop must stay on.

### D1. Start in phone mode (on the laptop)
1. Open **Documents** > **tv-remote**.
2. Double-click **start-with-phone.bat**.
3. The first time, Windows may ask "Allow access?" for Python. Tick **Private networks**, then click **Allow access**. (This lets your phone reach the laptop at home. Don't tick Public networks.)
4. The black window shows two things. Keep it open:
   - an address like `http://192.168.1.20:8765`
   - a **PIN** with 6 numbers

### D2. Allow your phone (one time)
1. On the phone, connect to your home Wi‑Fi.
2. Open **Chrome**.
3. Type the address from the black window in the top bar, for example `192.168.1.20:8765`, and go.
4. ✅ You see "📱 Allow this phone".
5. Type the PIN from the black window and tap **Allow**.
6. ✅ Success: the remote appears on your phone.

### D3. Put an icon on your phone's home screen
1. In Chrome, tap the **⋮** menu (top right).
2. Tap **Add to Home screen**, then **Add**.
3. ✅ A "TV Remote" icon is on your phone. Next time, start `start-with-phone.bat` on the laptop and tap the icon.

### If the phone can't open the page
| What you see | What to do |
|---|---|
| "This site can't be reached" | Check the phone is on home Wi‑Fi (not mobile data). Check the black window is open and was started with **start-with-phone.bat** |
| Still can't reach it | Windows Firewall may block it: Start > type `Allow an app through Windows Firewall` > find **Python** > tick **Private** > OK |
| "Wrong PIN" | Look at the black window again: after a phone is allowed or after 5 wrong tries, the PIN changes |
| The address changed | The laptop's address can change after a router restart. Use the new one from the black window and add the icon again |

---

## Remove the laptop's access to the TV
Delete everything inside the `data` folder (but keep the folder). The TV will ask for **Accept** again, and every phone must type a new PIN.
