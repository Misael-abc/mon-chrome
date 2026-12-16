import subprocess, re, os

# Télécharger cloudflared
url = (
    "https://github.com"
    + "/releases/latest/download/cloudflared-linux-amd64"
)
os.system(f"wget -q {url} -O cloudflared && chmod +x cloudflared")

# Lancer l'écran virtuel, Chrome et noVNC
subprocess.Popen(["Xvfb", ":1", "-screen", "0", "1280x720x24"])
subprocess.Popen(["fluxbox"], env={"DISPLAY": ":1"})
subprocess.Popen(
    ["chromium", "--no-sandbox", "--disable-dev-shm-usage", "--window-size=1280,720"],
    env={"DISPLAY": ":1"},
)
subprocess.Popen(["x11vnc", "-display", ":1", "-nopw", "-forever", "-shared"])
subprocess.Popen(["websockify", "--web=/usr/share/novnc/", "6080", "localhost:5900"])

# Créer le lien Cloudflare Tunnel
tunnel = subprocess.Popen(
    ["./cloudflared", "tunnel", "--url", "http://localhost:6080"],
    stderr=subprocess.PIPE,
    text=True,
)

for line in tunnel.stderr:
    match = re.search(r"https://[a-zA-Z0-9-]+\.trycloudflare\.com", line)
    if match:
        print("\n✅ OUVRE CE LIEN :", match.group(0) + "/vnc.html")
        break
