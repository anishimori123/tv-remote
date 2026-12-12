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

### A3. Find your TV's address
The address (called an IP address) is your TV's house number on your Wi‑Fi.

1. Turn on the TV.
2. On the TV remote, press ⚙️ **Settings**, then choose **All Settings**.
3. Go to **General** > **Network** > **Wi‑Fi Connection**.
4. Choose **Advanced Wi‑Fi Settings**.
5. Write down the **IP Address**. It looks like `192.168.1.25`.

### A4. Connect the laptop to the TV
1. Make sure the laptop and TV are on the **same home Wi‑Fi**.
2. Open **Documents** > **tv-remote**.
3. Double-click **start.bat**.
   - If Windows shows "Windows protected your PC", click **More info**, then **Run anyway**. (This appears because the file is new to your PC.)
4. A black window opens. The first time it says "setting up" for about 1 minute. **Keep this window open** while you use the remote.
5. Your browser opens the remote page.
6. Type the TV address in the box at the top and click **Save**.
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
| ⏻ Off | Turns the TV off |
| 🔇 Mute, 🔉 🔊 | Sound |
| ▲ ▼ ◀ ▶, OK, ↩ Back, 🏠 Home | Same as the TV remote |
| ⏪ ▶/⏸ ⏩ | Rewind, play/pause, fast forward |
| Netflix, YouTube, Browser | Opens that app on the TV |
| 🎬 Open my movies list on the TV | Opens your movies page in the TV's web browser |

Keyboard shortcuts: arrow keys move, **Enter** = OK, **Backspace** = Back.

### Movie night (right side of the page)
1. Type in **Search**, choose a **category**, or tick **Not seen only**.
2. Click **🎲 Pick tonight's film** for a random choice. Its name pops up on the TV.
3. On a film, click:
   - **▶ Trailer on TV**: YouTube opens on the TV and searches for the trailer.
   - **Netflix on TV**: Netflix opens on the TV.
   - **⌨ Type title on TV**: first open the **search box** in Netflix with the TV remote, then click this. The film name is typed for you.

💲 Netflix needs a subscription. Most films on YouTube cost money to rent or buy.

---

## Part C: If something goes wrong

| What you see | What to do |
|---|---|
| "Python was not found" | Do step A1 again, then restart the laptop |
| "No TV address yet" | Type the TV address and click **Save** (step A3) |
| "Failed to connect" or "Timed out" | Check the TV is on and on the same Wi‑Fi. The TV address can change after a router restart: check it again (A3) |
| No pop-up on the TV | Click a button again and look at the TV within 30 seconds |
| You pressed **Decline** by mistake | Open the `data` folder, delete `tv_config.json`, and start from A4 step 6 |
| "The remote program is not running" | The black window was closed. Double-click **start.bat** again |
| Trailer button only opens YouTube | Search on the TV yourself, and tell Claude so it can be improved |

---

## Remove the laptop's access to the TV
Delete everything inside the `data` folder (but keep the folder). The TV will ask for **Accept** again next time.
