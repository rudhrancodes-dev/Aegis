import tkinter as tk
import subprocess
from datetime import datetime
from main import build_detector, run_detection

BG      = "#0a0a0f"
NEON    = "#00f0ff"
DIM     = "#005f66"
RED     = "#ff003c"
GREEN   = "#00ff88"
BTN_BG  = "#001a1f"
FONT    = ("Courier", 11)
FONT_LG = ("Courier", 13, "bold")
FONT_XL = ("Courier", 15, "bold")

monitoring = False
job = None

def beep():
    subprocess.Popen(["afplay", "/System/Library/Sounds/Basso.aiff"])

def append_log(text, is_threat):
    ts = datetime.now().strftime("%H:%M:%S")
    tag = "alert" if is_threat else "normal"
    log.config(state=tk.NORMAL)
    log.insert(tk.END, f"  [{ts}] {text}\n", tag)
    log.see(tk.END)
    log.config(state=tk.DISABLED)
    status_label.config(
        text="[ THREAT DETECTED ]" if is_threat else "[ SYSTEM SAFE ]",
        fg=RED if is_threat else GREEN
    )
    if is_threat:
        beep()

def tick():
    global job
    if monitoring:
        results = run_detection(detector, n_samples=20)
        alerts = [r for r in results if r["status"] == "ALERT"]
        for r in alerts:
            seen = "  (repeat)" if r["seen_before"] else ""
            append_log(f"ALERT  \u2192 IP {r['ip']}  score {r['score']:.3f}{seen}", True)
        if not alerts:
            append_log(f"NORMAL \u2192 {len(results)} packets clean", False)
        job = root.after(1000, tick)

def toggle():
    global monitoring, job
    monitoring = not monitoring
    if monitoring:
        btn.config(text="■  Stop Monitoring")
        tick()
    else:
        if job:
            root.after_cancel(job)
        btn.config(text="▶  Start Monitoring")
        status_label.config(text="[ STANDBY ]", fg=DIM)

def on_enter(e): btn.config(bg="#003a45")
def on_leave(e): btn.config(bg=BTN_BG)

if __name__ == "__main__":
    detector = build_detector()

    root = tk.Tk()
    root.title("AEGIS")
    root.configure(bg=BG)
    root.resizable(False, False)
    root.geometry("600x520")

    tk.Label(root, text="AEGIS", font=("Courier", 28, "bold"), bg=BG, fg=NEON).pack(pady=(24, 0))
    tk.Label(root, text="Neural Defense System", font=FONT_LG, bg=BG, fg=DIM).pack(pady=(2, 16))

    tk.Frame(root, bg=DIM, height=1).pack(fill=tk.X, padx=30)

    status_label = tk.Label(root, text="[ STANDBY ]", font=FONT_XL, bg=BG, fg=DIM)
    status_label.pack(pady=16)

    btn = tk.Button(
        root, text="▶  Start Monitoring",
        font=FONT_LG, bg=BTN_BG, fg=NEON,
        activebackground="#003a45", activeforeground=NEON,
        relief=tk.FLAT, bd=0, padx=20, pady=10,
        highlightthickness=1, highlightbackground=NEON,
        cursor="hand2", command=toggle
    )
    btn.pack(pady=(0, 16))
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

    tk.Frame(root, bg=DIM, height=1).pack(fill=tk.X, padx=30)

    log_frame = tk.Frame(root, bg=BG)
    log_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=16)

    scrollbar = tk.Scrollbar(log_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    log = tk.Text(
        log_frame, font=FONT, bg="#05050a", fg=NEON,
        insertbackground=NEON, relief=tk.FLAT,
        yscrollcommand=scrollbar.set, state=tk.DISABLED,
        height=10, padx=8, pady=8
    )
    log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    log.tag_config("alert",  foreground=RED)
    log.tag_config("normal", foreground=GREEN)

    scrollbar.config(command=log.yview)

    root.mainloop()
