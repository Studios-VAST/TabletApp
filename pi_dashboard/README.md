# Pi Dashboard (Native Tkinter)

A lightweight, touch-friendly dashboard designed for Raspberry Pi 1 (or any low-power device) running **Raspberry Pi OS Lite (Legacy 32-bit)**.

It features:
*   **Weather:** Real-time data from Open-Meteo (no API key required).
*   **Calendar:** Displays upcoming events from an ICS feed (Google, FamilyWall, Outlook).
*   **Browser Launcher:** Quickly launch a web browser for recipes or other needs.
*   **Native UI:** Built with Python & Tkinter for minimal memory usage (~50MB RAM).

## 🛠 Prerequisites (Raspberry Pi OS Lite)

Since you are using the **Lite** version (no desktop environment), we need to install a minimal display server (Xorg) and a window manager (Openbox) to show the GUI.

### 1. Update System
```bash
sudo apt update
sudo apt upgrade -y
```

### 2. Install Display Server & Window Manager
We use `openbox` as a lightweight window manager.
```bash
sudo apt install --no-install-recommends xserver-xorg x11-xserver-utils xinit openbox -y
```

### 3. Install Python Dependencies & Browser
You need `python3-tk` for the GUI and a browser (e.g., Chromium) for the web launcher.
```bash
sudo apt install python3-tk python3-pip chromium-browser -y
```

> **Note:** On a Raspberry Pi 1, Chromium might be slow. You can try lighter browsers like `dillo` or `midori`, but they may not render modern recipe sites well.
> If you choose another browser, update the settings in the dashboard later.

### 4. Install Python Libraries
Navigate to the project folder and install the required Python packages.

**Recommended (using a virtual environment):**
```bash
sudo apt install python3-venv -y
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Or globally (easier for beginners on Lite):**
```bash
pip3 install -r requirements.txt --break-system-packages
```

---

## 🚀 How to Run

### Manual Start
To start the dashboard, you need to launch the X server.

1.  Type `startx` to start the Openbox session.
2.  Right-click anywhere on the blank screen -> Terminal (if installed) or open a terminal before `startx`.
3.  Run:
    ```bash
    python3 /path/to/pi_dashboard/main.py
    ```

### Automatic Start (Kiosk Mode)
To have the dashboard start automatically when you plug in the Pi:

1.  **Configure Openbox Autostart:**
    Create or edit the autostart file for your user:
    ```bash
    mkdir -p ~/.config/openbox
    nano ~/.config/openbox/autostart
    ```

2.  **Add the following lines:**
    ```bash
    # Disable screen saver / power management
    xset s off
    xset -dpms
    xset s noblank

    # Start the Dashboard (replace /home/pi/pi_dashboard with your actual path)
    # If using venv: /home/pi/pi_dashboard/venv/bin/python3 /home/pi/pi_dashboard/main.py &
    python3 /home/pi/pi_dashboard/main.py &
    ```

3.  **Auto-login & Start X:**
    *   Run `sudo raspi-config`
    *   Go to **System Options** -> **Boot / Auto Login** -> **Console Autologin**.
    *   Finish and Reboot.
    *   Finally, add `startx` to your shell profile so X starts automatically:
        ```bash
        echo '[[ -z $DISPLAY && $XDG_VTNR -eq 1 ]] && startx' >> ~/.bash_profile
        ```

---

## ⚙️ Configuration

You can configure settings directly on the dashboard via the **SETTINGS** tab, or by editing `config.json` manually.

*   **Weather:** Enter your City Name, Latitude, and Longitude.
*   **Calendar:** Paste your ICS link.
    *   *FamilyWall:* Go to Calendar Settings -> Export to ICS -> Copy URL.
    *   *Google:* Settings -> "Secret address in iCal format".
*   **Browser:** Command to launch (default: `chromium-browser`).

## 🖥 Troubleshooting

*   **"No module named tkinter"**: Run `sudo apt install python3-tk`.
*   **Screen is black**: Tap the screen (if DPMS wasn't disabled correctly) or check HDMI connections.
*   **Calendar not loading**: Ensure the Pi has internet access and the ICS URL is reachable (not a private local network link unless you are on the same network).
