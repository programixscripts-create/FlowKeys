#!/usr/bin/env python3
"""
FlowKeys v3
Run:  python flowkeys.py  (as Administrator for game input)
Deps: pip install pyautogui keyboard Pillow
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, colorchooser
import json, time, threading, os, webbrowser, random, copy, datetime, shutil

# ══════════════════════════════════════════════════════════════════════════════
#  THEMES
# ══════════════════════════════════════════════════════════════════════════════
THEMES = {
    "dark": {
        "bg":"#0b0c10","panel":"#13141a","card":"#1a1b23","card2":"#21222c",
        "border":"#2a2b38","border2":"#353648","text":"#e2e4f0","text2":"#7b7d96",
        "text3":"#44465a","green":"#3dffa0","purple":"#8b7cf8","red":"#ff5a6e",
        "orange":"#ffaa3d","blue":"#3db8ff","pink":"#f06abe","teal":"#3dffd4","yellow":"#ffe066",
    },
    "light": {
        "bg":"#f0f1f5","panel":"#e2e4ec","card":"#ffffff","card2":"#f5f6fa",
        "border":"#d0d2de","border2":"#b8bace","text":"#1a1b2e","text2":"#5a5c78",
        "text3":"#9a9cb8","green":"#00b86b","purple":"#6c5ce7","red":"#e63950",
        "orange":"#e8820a","blue":"#0a7de8","pink":"#d4488a","teal":"#00a896","yellow":"#c8a800",
    }
}
C = dict(THEMES["dark"])

FM  = ("Consolas", 10)
FMB = ("Consolas", 10, "bold")
FT  = ("Consolas", 13, "bold")
FS  = ("Consolas",  9)
FSB = ("Consolas",  9, "bold")
FXS = ("Consolas",  8)

# ══════════════════════════════════════════════════════════════════════════════
#  BLOCK CATALOGUE
# ══════════════════════════════════════════════════════════════════════════════
CATEGORIES = [
    ("Mouse", "🖱", "red", [
        ("click",         "●","Left Click",        [("x","int","X"),("y","int","Y"),("button","select:left|right|middle","Btn")]),
        ("right_click",   "●","Right Click",        [("x","int","X"),("y","int","Y")]),
        ("double_click",  "●","Double Click",       [("x","int","X"),("y","int","Y")]),
        ("triple_click",  "●","Triple Click",       [("x","int","X"),("y","int","Y")]),
        ("move_mouse",    "→","Move To",            [("x","int","X"),("y","int","Y"),("speed","select:instant|fast|normal|slow","Speed")]),
        ("move_smooth",   "~","Move Smooth",        [("x","int","X"),("y","int","Y"),("duration","float","Secs"),("curve","select:linear|ease|arc","Curve")]),
        ("mouse_down",    "↓","Mouse Down",         [("x","int","X"),("y","int","Y"),("button","select:left|right|middle","Btn")]),
        ("mouse_up",      "↑","Mouse Up",           [("x","int","X"),("y","int","Y"),("button","select:left|right|middle","Btn")]),
        ("scroll_up",     "↑","Scroll Up",          [("amount","int","Clicks")]),
        ("scroll_down",   "↓","Scroll Down",        [("amount","int","Clicks")]),
        ("drag_to",       "⤳","Drag To",            [("x1","int","Fx"),("y1","int","Fy"),("x2","int","Tx"),("y2","int","Ty"),("speed","select:instant|fast|normal|slow","Speed")]),
        ("spam_click",    "⚡","Spam Click",         [("x","int","X"),("y","int","Y"),("times","int","Times"),("delay","float","Delay s")]),
    ]),
    ("Keyboard", "⌨", "purple", [
        ("key_press",     "▸","Key Press",          [("key","key","Key combo")]),
        ("key_down",      "↓","Key Down",           [("key","key","Key")]),
        ("key_up",        "↑","Key Up",             [("key","key","Key")]),
        ("hold_key",      "�hold","Hold Key",        [("key","key","Key"),("duration","float","Hold secs")]),
        ("type_text",     "T","Type Text",          [("text","str","Text"),("interval","float","Interval s")]),
        ("hotkey",        "⌘","Hotkey",             [("keys","key","e.g. ctrl+c")]),
        ("paste",         "⎘","Paste",              []),
        ("select_all",    "▣","Select All",         []),
        ("undo",          "↩","Undo",               []),
        ("redo",          "↪","Redo",               []),
        ("enter_key",     "↵","Enter",              []),
        ("tab_key",       "⇥","Tab",                []),
        ("escape_key",    "✕","Escape",             []),
    ]),
    ("Timing", "⏱", "blue", [
        ("wait",          "⏳","Wait",              [("seconds","float","Seconds")]),
        ("wait_random",   "⁇","Wait Random",        [("min","float","Min s"),("max","float","Max s")]),
        ("humanizer",     "👤","Humanizer",          [("min","float","Min s"),("max","float","Max s")]),
    ]),
    ("Loop", "🔁", "teal", [
        ("repeat",        "↺","Repeat N Times",     [("times","int","Times"),("delay","float","Delay s")]),
        ("while_loop",    "∞","While Loop",         [("condition","select:always|key_held|pixel_color","Condition"),("key","key","Key (if key_held)"),("max","int","Max iters (0=∞)")]),
        ("for_loop",      "#","For Loop",           [("var","str","Var name"),("start","int","Start"),("end","int","End"),("step","int","Step")]),
        ("break_loop",    "◼","Break",              []),
        ("end_loop",      "⊡","End Loop",           []),
    ]),
    ("Flow", "🔀", "green", [
        ("if_window",     "?","If Window Title",    [("title","str","Title contains")]),
        ("if_pixel",      "?","If Pixel Color",     [("x","int","X"),("y","int","Y"),("color","str","#RRGGBB"),("tolerance","int","Tolerance 0-255")]),
        ("if_key_held",   "?","If Key Held",        [("key","key","Key")]),
        ("else_block",    "⊘","Else",               []),
        ("end_if",        "⊡","End If",             []),
        ("comment",       "#","Comment",            [("text","str","Note")]),
        ("label",         "⚑","Label",              [("name","str","Label name")]),
        ("goto_label",    "↷","Go To Label",        [("name","str","Label name")]),
        ("stop_macro",    "◼","Stop Macro",         []),
    ]),
    ("Vision", "👁", "pink", [
        ("find_image",    "🔍","Find Image",         [("path","str","Image path"),("confidence","float","Confidence 0-1"),("var","str","Store result var")]),
        ("click_image",   "🖱","Click Image",        [("path","str","Image path"),("confidence","float","Confidence 0-1")]),
        ("wait_image",    "⏳","Wait for Image",     [("path","str","Image path"),("timeout","float","Timeout s"),("confidence","float","Confidence 0-1")]),
        ("color_picker",  "🎨","Get Pixel Color",    [("x","int","X"),("y","int","Y"),("var","str","Store result var")]),
        ("screenshot",    "📷","Screenshot",         [("path","str","Save path")]),
        ("focus_window",  "🪟","Focus Window",       [("title","str","Window title")]),
    ]),
    ("System", "🖥", "orange", [
        ("run_command",   "⚡","Run Command",        [("cmd","str","Command"),("wait","select:yes|no","Wait?")]),
        ("open_url",      "🌐","Open URL",           [("url","str","URL")]),
        ("open_file",     "📂","Open File",          [("path","str","File path")]),
        ("kill_process",  "✕","Kill Process",       [("name","str","Process name")]),
        ("set_volume",    "🔊","Set Volume",         [("level","int","0-100")]),
        ("env_var",       "$","Set Env Var",        [("name","str","Name"),("value","str","Value")]),
    ]),
    ("Clipboard", "📋", "teal", [
        ("copy_text",     "⎘","Copy Text",          [("text","str","Text")]),
        ("clear_clip",    "✕","Clear Clipboard",    []),
    ]),
    ("Alerts", "🔔", "pink", [
        ("notify",        "🔔","Notification",       [("title","str","Title"),("message","str","Message")]),
        ("msgbox",        "💬","Message Box",        [("title","str","Title"),("message","str","Message"),("type","select:info|warning|error","Type")]),
        ("sound_beep",    "♪","Beep",               [("freq","int","Hz"),("dur","int","ms")]),
    ]),
    ("Files", "📁", "yellow", [
        ("write_file",    "✎","Write File",         [("path","str","Path"),("text","str","Content"),("mode","select:overwrite|append","Mode")]),
        ("delete_file",   "🗑","Delete File",        [("path","str","Path")]),
        ("copy_file",     "⎘","Copy File",          [("src","str","Source"),("dst","str","Dest")]),
        ("create_dir",    "📁","Create Folder",      [("path","str","Path")]),
    ]),
]

BLOCK_DEFS = {}
for _cn, _ci, _cc, _blocks in CATEGORIES:
    for _bt, _ic, _lb, _ps in _blocks:
        BLOCK_DEFS[_bt] = {"icon":_ic,"color":_cc,"label":_lb,"params":_ps,"cat":_cn}

# Built-in templates
TEMPLATES = {
    "Spam W Key (Gaming)": [
        {"type":"hold_key","params":{"key":"w","duration":"0.1"}},
        {"type":"wait_random","params":{"min":"0.05","max":"0.15"}},
    ],
    "Auto Clicker": [
        {"type":"spam_click","params":{"x":"0","y":"0","times":"10","delay":"0.1"}},
    ],
    "Select All + Copy": [
        {"type":"select_all","params":{}},
        {"type":"wait","params":{"seconds":"0.05"}},
        {"type":"hotkey","params":{"keys":"ctrl+c"}},
    ],
    "Open Notepad + Type": [
        {"type":"run_command","params":{"cmd":"notepad","wait":"no"}},
        {"type":"wait","params":{"seconds":"1.5"}},
        {"type":"type_text","params":{"text":"Hello from FlowKeys!","interval":"0.05"}},
    ],
    "Screenshot + Save": [
        {"type":"screenshot","params":{"path":"screenshot.png"}},
        {"type":"notify","params":{"title":"Done","message":"Screenshot saved!"}},
    ],
}

# ══════════════════════════════════════════════════════════════════════════════
#  DATA MODEL
# ══════════════════════════════════════════════════════════════════════════════
_bid = 0
def _nid():
    global _bid; _bid += 1; return f"b{_bid}"

class Block:
    def __init__(self, bt):
        self.id    = _nid()
        self.btype = bt
        self.params = {p[0]:"" for p in BLOCK_DEFS[bt]["params"]}
    def clone(self):
        b = Block.__new__(Block)
        b.id     = _nid()
        b.btype  = self.btype
        b.params = dict(self.params)
        return b

class Macro:
    def __init__(self, name="New Macro"):
        self.id       = f"m{id(self)}"
        self.name     = name
        self.blocks   = []
        self.keybind  = None
        self.enabled  = True
        self.schedule = None   # {"type":"time","value":"14:30"} or {"type":"interval","value":"60"}

# ══════════════════════════════════════════════════════════════════════════════
#  DIRECTINPUT SCAN CODES
# ══════════════════════════════════════════════════════════════════════════════
SC = {
    "escape":0x01,"1":0x02,"2":0x03,"3":0x04,"4":0x05,"5":0x06,"6":0x07,
    "7":0x08,"8":0x09,"9":0x0A,"0":0x0B,"minus":0x0C,"equals":0x0D,
    "backspace":0x0E,"tab":0x0F,"q":0x10,"w":0x11,"e":0x12,"r":0x13,
    "t":0x14,"y":0x15,"u":0x16,"i":0x17,"o":0x18,"p":0x19,
    "lbracket":0x1A,"rbracket":0x1B,"enter":0x1C,"ctrl":0x1D,"lctrl":0x1D,
    "a":0x1E,"s":0x1F,"d":0x20,"f":0x21,"g":0x22,"h":0x23,"j":0x24,
    "k":0x25,"l":0x26,"semicolon":0x27,"quote":0x28,"grave":0x29,
    "shift":0x2A,"lshift":0x2A,"backslash":0x2B,
    "z":0x2C,"x":0x2D,"c":0x2E,"v":0x2F,"b":0x30,"n":0x31,"m":0x32,
    "comma":0x33,"period":0x34,"slash":0x35,"rshift":0x36,
    "alt":0x38,"lalt":0x38,"space":0x39,"capslock":0x3A,
    "f1":0x3B,"f2":0x3C,"f3":0x3D,"f4":0x3E,"f5":0x3F,"f6":0x40,
    "f7":0x41,"f8":0x42,"f9":0x43,"f10":0x44,"numlock":0x45,
    "f11":0x57,"f12":0x58,
    "up":0x48,"down":0x50,"left":0x4B,"right":0x4D,
    "home":0x47,"end":0x4F,"pageup":0x49,"pagedown":0x51,
    "insert":0x52,"delete":0x53,"del":0x53,
    "rctrl":0x1D,"ralt":0x38,"win":0x5B,
}
SC_EXTENDED = {"up","down","left","right","home","end","pageup","pagedown","insert","delete","del","rctrl","ralt"}
KEY_ALIASES = {
    "control":"ctrl","lcontrol":"lctrl","rcontrol":"rctrl",
    "lmenu":"lalt","rmenu":"ralt","menu":"alt",
    "return":"enter","back":"backspace","prior":"pageup","next":"pagedown",
    "capital":"capslock","lshift":"shift",
}

def _norm_key(name):
    return KEY_ALIASES.get(name.lower().strip(), name.lower().strip())

def di_key_dn(name):
    import ctypes
    n = _norm_key(name)
    sc = SC.get(n)
    if not sc: return
    flags = 0x0008
    if n in SC_EXTENDED: flags |= 0x0001
    ctypes.windll.user32.keybd_event(0, sc, flags, 0)

def di_key_up(name):
    import ctypes
    n = _norm_key(name)
    sc = SC.get(n)
    if not sc: return
    flags = 0x0008 | 0x0002
    if n in SC_EXTENDED: flags |= 0x0001
    ctypes.windll.user32.keybd_event(0, sc, flags, 0)

def di_key_tap(name, duration=0.05):
    di_key_dn(name); time.sleep(duration); di_key_up(name)

def di_hotkey(combo):
    parts = [_norm_key(p) for p in combo.split("+")]
    for p in parts: di_key_dn(p)
    time.sleep(0.05)
    for p in reversed(parts): di_key_up(p)

def di_type(text, interval=0.05):
    import ctypes
    CHAR_MAP = {c:c for c in "abcdefghijklmnopqrstuvwxyz0123456789"}
    CHAR_MAP.update({" ":"space","\n":"enter","\t":"tab",
                     "-":"minus","=":"equals","[":"lbracket","]":"rbracket",
                     ";":"semicolon","'":"quote","`":"grave",
                     ",":"comma",".":"period","/":"slash","\\":  "backslash"})
    SHIFT_MAP = {c.upper():c for c in "abcdefghijklmnopqrstuvwxyz"}
    SHIFT_MAP.update({"!":"1","@":"2","#":"3","$":"4","%":"5","^":"6",
                      "&":"7","*":"8","(":"9",")":"0","_":"minus","+":"equals",
                      "{":"lbracket","}":"rbracket",":":"semicolon",'"':"quote",
                      "~":"grave","<":"comma",">":"period","?":"slash","|":"backslash"})
    for ch in text:
        if ch in CHAR_MAP:
            di_key_tap(CHAR_MAP[ch])
        elif ch in SHIFT_MAP:
            di_key_dn("shift"); time.sleep(0.02)
            di_key_tap(SHIFT_MAP[ch])
            di_key_up("shift")
        time.sleep(interval)

# ══════════════════════════════════════════════════════════════════════════════
#  SMOOTH MOUSE MOVEMENT
# ══════════════════════════════════════════════════════════════════════════════
def smooth_move(x2, y2, duration=0.5, curve="linear"):
    try:
        import pyautogui as pag
        import math
        cx, cy = pag.position()
        steps  = max(int(duration * 60), 2)
        for i in range(1, steps + 1):
            t = i / steps
            if curve == "ease":
                t = t * t * (3 - 2 * t)
            elif curve == "arc":
                t2 = t * t * (3 - 2 * t)
                arc_x = cx + (x2 - cx) * t2
                arc_y = cy + (y2 - cy) * t2 - math.sin(t * math.pi) * 80
                pag.moveTo(int(arc_x), int(arc_y), _pause=False)
                time.sleep(duration / steps)
                continue
            nx = cx + (x2 - cx) * t
            ny = cy + (y2 - cy) * t
            pag.moveTo(int(nx), int(ny), _pause=False)
            time.sleep(duration / steps)
    except Exception as ex:
        print(f"[FlowKeys] smooth_move error: {ex}")

# ══════════════════════════════════════════════════════════════════════════════
#  APP
# ══════════════════════════════════════════════════════════════════════════════
class FlowKeys(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("FlowKeys v3")
        self.geometry("1260x760")
        self.minsize(960, 580)
        self.configure(bg=C["bg"])

        self.macros     = []
        self.active     = None
        self.global_on  = True
        self.theme_name = "dark"
        self._drag_from = None
        self._drag_y0   = 0
        self._undo_stack= []   # list of (macro_id, blocks_snapshot)
        self._redo_stack= []
        self._sched_thread = None
        self._stop_sched   = threading.Event()
        self._running_macro= False

        self._setup_ttk()
        self._ui()
        self._new_macro(silent=True)
        self.bind_all("<KeyPress>",    self._global_key)
        self.bind_all("<Control-z>",   lambda e: self._undo())
        self.bind_all("<Control-y>",   lambda e: self._redo())
        self.after(500, self._start_global_hotkeys)
        self.after(1000, self._sched_loop)
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    # ── TTK style ─────────────────────────────────────────────────────────────
    def _setup_ttk(self):
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure("TScrollbar", background=C["card2"], troughcolor=C["panel"],
                    bordercolor=C["panel"], arrowcolor=C["text3"], relief="flat")
        s.configure("TCombobox", fieldbackground=C["card2"], background=C["card2"],
                    foreground=C["text"], selectbackground=C["card2"],
                    selectforeground=C["text"], arrowcolor=C["text2"])
        s.map("TCombobox",
              fieldbackground=[("readonly",C["card2"])],
              foreground=[("readonly",C["text"])])

    def _apply_theme(self):
        C.update(THEMES[self.theme_name])
        self._setup_ttk()
        self.configure(bg=C["bg"])
        # rebuild whole UI
        for w in self.winfo_children(): w.destroy()
        self._ui()
        if self.macros: self._select(self.active or self.macros[0])
        else: self._new_macro(silent=True)

    # ── Root layout ───────────────────────────────────────────────────────────
    def _ui(self):
        self._header()
        body = tk.Frame(self, bg=C["bg"])
        body.pack(fill=tk.BOTH, expand=True)

        self._pal_pane = tk.Frame(body, bg=C["panel"], width=218)
        self._pal_pane.pack(side=tk.LEFT, fill=tk.Y)
        self._pal_pane.pack_propagate(False)

        self._right_pane = tk.Frame(body, bg=C["panel"], width=228)
        self._right_pane.pack(side=tk.RIGHT, fill=tk.Y)
        self._right_pane.pack_propagate(False)

        self._centre = tk.Frame(body, bg=C["bg"])
        self._centre.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self._palette()
        self._canvas_area()
        self._macro_panel()

    # ── Header ────────────────────────────────────────────────────────────────
    def _header(self):
        h = tk.Frame(self, bg=C["panel"], height=52)
        h.pack(fill=tk.X)
        h.pack_propagate(False)

        lf = tk.Frame(h, bg=C["panel"])
        lf.pack(side=tk.LEFT, padx=14)
        tk.Label(lf, text="⬡", font=("Consolas",18,"bold"), fg=C["green"], bg=C["panel"]).pack(side=tk.LEFT)
        tk.Label(lf, text=" Flow", font=("Consolas",15,"bold"), fg=C["text"], bg=C["panel"]).pack(side=tk.LEFT)
        tk.Label(lf, text="Keys", font=("Consolas",15,"bold"), fg=C["green"], bg=C["panel"]).pack(side=tk.LEFT)
        tk.Label(lf, text=" v3", font=FXS, fg=C["text3"], bg=C["panel"]).pack(side=tk.LEFT, pady=(8,0))

        tk.Frame(h, bg=C["border"], width=1).pack(side=tk.LEFT, fill=tk.Y, pady=12)

        btns = [
            ("▶ Run",      self._run_macro,       C["green"],  "#000"),
            ("+ Macro",    self._new_macro,        C["purple"], "#fff"),
            ("⧉ Dupe",     self._duplicate_macro,  C["card2"],  C["text"]),
            ("📋 Templates",self._open_templates,   C["card2"],  C["text"]),
            ("💾 Save",     self._save_json,        C["card2"],  C["text"]),
            ("📂 Load",     self._load_json,        C["card2"],  C["text"]),
        ]
        for txt, cmd, bg, fg in reversed(btns):
            self._hbtn(h, txt, cmd, bg, fg).pack(side=tk.RIGHT, padx=4, pady=12)

        tk.Frame(h, bg=C["border"], width=1).pack(side=tk.RIGHT, fill=tk.Y, pady=12)

        # theme toggle
        self._theme_btn = self._hbtn(h, "☀ Light", self._toggle_theme, C["card2"], C["yellow"])
        self._theme_btn.pack(side=tk.RIGHT, padx=6, pady=12)

        # global toggle
        self._gb = tk.Label(h, text="● ALL ON", font=FSB, fg=C["green"],
                            bg=C["card2"], cursor="hand2", padx=12, pady=5)
        self._gb.pack(side=tk.RIGHT, padx=4, pady=12)
        self._gb.bind("<Button-1>", lambda e: self._toggle_global())

    def _hbtn(self, parent, text, cmd, bg=None, fg=None):
        bg = bg or C["card2"]; fg = fg or C["text"]
        hover = C["border2"] if bg == C["card2"] else bg
        f = tk.Frame(parent, bg=bg, cursor="hand2")
        lbl = tk.Label(f, text=text, font=FSB, fg=fg, bg=bg, padx=12, pady=5)
        lbl.pack()
        for w in (f, lbl):
            w.bind("<Button-1>", lambda e: cmd())
            w.bind("<Enter>",  lambda e: [f.configure(bg=hover), lbl.configure(bg=hover)])
            w.bind("<Leave>",  lambda e: [f.configure(bg=bg),    lbl.configure(bg=bg)])
        return f

    # ── Palette ───────────────────────────────────────────────────────────────
    def _palette(self):
        p = self._pal_pane
        tf = tk.Frame(p, bg=C["panel"])
        tf.pack(fill=tk.X, padx=10, pady=(10,4))
        tk.Label(tf, text="BLOCKS", font=FSB, fg=C["text3"], bg=C["panel"]).pack(side=tk.LEFT)
        tk.Label(tf, text=str(len(BLOCK_DEFS)), font=FSB, fg=C["green"], bg=C["panel"]).pack(side=tk.RIGHT)

        sf = tk.Frame(p, bg=C["card2"], highlightbackground=C["border"], highlightthickness=1)
        sf.pack(fill=tk.X, padx=8, pady=(0,6))
        tk.Label(sf, text="⌕", font=FM, fg=C["text3"], bg=C["card2"], padx=6).pack(side=tk.LEFT)
        self._sv = tk.StringVar()
        self._sv.trace_add("write", lambda *_: self._filter_pal())
        tk.Entry(sf, textvariable=self._sv, font=FM, bg=C["card2"], fg=C["text"],
                 insertbackground=C["green"], relief=tk.FLAT, bd=0
                 ).pack(side=tk.LEFT, fill=tk.X, expand=True, pady=5, padx=(0,6))

        wrap = tk.Frame(p, bg=C["panel"])
        wrap.pack(fill=tk.BOTH, expand=True)
        c = tk.Canvas(wrap, bg=C["panel"], highlightthickness=0, bd=0)
        sb = ttk.Scrollbar(wrap, orient=tk.VERTICAL, command=c.yview)
        c.configure(yscrollcommand=sb.set)
        sb.pack(side=tk.RIGHT, fill=tk.Y)
        c.pack(fill=tk.BOTH, expand=True)
        self._pi = tk.Frame(c, bg=C["panel"])
        win = c.create_window((0,0), window=self._pi, anchor=tk.NW)
        self._pi.bind("<Configure>", lambda e: c.configure(scrollregion=c.bbox("all")))
        c.bind("<Configure>", lambda e: c.itemconfigure(win, width=e.width))
        c.bind("<MouseWheel>", lambda e: c.yview_scroll(-1*(1 if e.delta>0 else -1),"units"))
        self._pal_c = c
        self._render_pal()

    def _render_pal(self, filt=""):
        for w in self._pi.winfo_children(): w.destroy()
        ft = filt.lower()
        for cat_name, cat_icon, cat_color_key, blocks in CATEGORIES:
            col = C[cat_color_key]
            vis = [(bt,ic,lb,ps) for bt,ic,lb,ps in blocks
                   if not ft or ft in lb.lower() or ft in bt.lower() or ft in cat_name.lower()]
            if not vis: continue
            ch = tk.Frame(self._pi, bg=C["panel"])
            ch.pack(fill=tk.X, padx=8, pady=(10,2))
            tk.Frame(ch, width=3, bg=col).pack(side=tk.LEFT, fill=tk.Y, padx=(0,6))
            tk.Label(ch, text=f"{cat_icon}  {cat_name}", font=FSB, fg=col, bg=C["panel"]).pack(side=tk.LEFT)
            tk.Label(ch, text=str(len(vis)), font=FXS, fg=C["text3"], bg=C["panel"]).pack(side=tk.RIGHT)
            for bt, ic, lb, _ in vis:
                self._pal_row(bt, ic, col, lb)
        tk.Frame(self._pi, bg=C["panel"], height=16).pack()

    def _filter_pal(self): self._render_pal(self._sv.get())

    def _pal_row(self, btype, icon, color, label):
        f = tk.Frame(self._pi, bg=C["card"], cursor="hand2",
                     highlightbackground=C["border"], highlightthickness=1)
        f.pack(fill=tk.X, padx=8, pady=2)
        tk.Frame(f, width=3, bg=color).pack(side=tk.LEFT, fill=tk.Y)
        tk.Label(f, text=icon, font=FMB, fg=color, bg=C["card"], padx=8, pady=6).pack(side=tk.LEFT)
        tk.Label(f, text=label, font=FMB, fg=C["text"], bg=C["card"], anchor=tk.W).pack(side=tk.LEFT, fill=tk.X, expand=True)

        def enter(e):
            f.configure(bg=C["card2"], highlightbackground=color)
            for ch in f.winfo_children(): 
                try: ch.configure(bg=C["card2"])
                except: pass
        def leave(e):
            f.configure(bg=C["card"], highlightbackground=C["border"])
            for ch in f.winfo_children():
                try: ch.configure(bg=C["card"])
                except: pass

        for w in [f] + list(f.winfo_children()):
            w.bind("<Button-1>", lambda e, bt=btype: self._add_block(bt))
            w.bind("<Enter>", enter); w.bind("<Leave>", leave)
            for gc in w.winfo_children():
                gc.bind("<Button-1>", lambda e, bt=btype: self._add_block(bt))
                gc.bind("<Enter>", enter); gc.bind("<Leave>", leave)

    # ── Canvas ────────────────────────────────────────────────────────────────
    def _canvas_area(self):
        tb = tk.Frame(self._centre, bg=C["panel"], height=44)
        tb.pack(fill=tk.X); tb.pack_propagate(False)
        tk.Label(tb, text="Name:", font=FSB, fg=C["text2"], bg=C["panel"]).pack(side=tk.LEFT, padx=(14,5))
        self._nv = tk.StringVar()
        self._nv.trace_add("write", self._on_name)
        tk.Entry(tb, textvariable=self._nv, font=FMB, bg=C["card2"], fg=C["text"],
                 insertbackground=C["green"], relief=tk.FLAT, bd=0, width=22,
                 highlightbackground=C["border"], highlightthickness=1
                 ).pack(side=tk.LEFT, pady=10, ipady=4)

        # schedule button
        self._sched_lbl = tk.Label(tb, text="⏰ No Schedule", font=FXS,
                                   fg=C["text3"], bg=C["card2"], cursor="hand2",
                                   padx=8, pady=5)
        self._sched_lbl.pack(side=tk.LEFT, padx=8)
        self._sched_lbl.bind("<Button-1>", lambda e: self._open_schedule())

        # undo/redo
        self._hbtn(tb, "↩ Undo", self._undo, C["card2"], C["text2"]).pack(side=tk.RIGHT, padx=3, pady=10)
        self._hbtn(tb, "↪ Redo", self._redo, C["card2"], C["text2"]).pack(side=tk.RIGHT, padx=3, pady=10)
        self._hbtn(tb, "🗑 Clear", self._clear_canvas, C["card2"], C["red"]).pack(side=tk.RIGHT, padx=8, pady=10)

        tk.Frame(self._centre, bg=C["border"], height=1).pack(fill=tk.X)

        wrap = tk.Frame(self._centre, bg=C["bg"])
        wrap.pack(fill=tk.BOTH, expand=True)
        self._cv = tk.Canvas(wrap, bg=C["bg"], highlightthickness=0, bd=0)
        vsb = ttk.Scrollbar(wrap, orient=tk.VERTICAL, command=self._cv.yview)
        self._cv.configure(yscrollcommand=vsb.set)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        self._cv.pack(fill=tk.BOTH, expand=True)
        self._bf = tk.Frame(self._cv, bg=C["bg"])
        self._cw = self._cv.create_window((0,0), window=self._bf, anchor=tk.NW)
        self._bf.bind("<Configure>", lambda e: self._cv.configure(scrollregion=self._cv.bbox("all")))
        self._cv.bind("<Configure>", lambda e: self._cv.itemconfigure(self._cw, width=e.width))
        self._cv.bind("<MouseWheel>", lambda e: self._cv.yview_scroll(-1*(1 if e.delta>0 else -1),"units"))

    def _render_canvas(self):
        for w in self._bf.winfo_children(): w.destroy()
        m = self.active
        if not m: return
        # update schedule label
        if hasattr(self, "_sched_lbl"):
            if m.schedule:
                st = m.schedule.get("type","")
                sv = m.schedule.get("value","")
                self._sched_lbl.configure(text=f"⏰ {st}: {sv}", fg=C["orange"])
            else:
                self._sched_lbl.configure(text="⏰ No Schedule", fg=C["text3"])
        if not m.blocks:
            ef = tk.Frame(self._bf, bg=C["bg"])
            ef.pack(expand=True, fill=tk.BOTH, pady=80)
            tk.Label(ef, text="⬡", font=("Consolas",36,"bold"), fg=C["border2"], bg=C["bg"]).pack()
            tk.Label(ef, text="Click any block in the palette to add it", font=FM, fg=C["text3"], bg=C["bg"]).pack(pady=6)
            tk.Label(ef, text="Grab  ⠿  to drag-reorder  •  Ctrl+Z to undo", font=FS, fg=C["text3"], bg=C["bg"]).pack()
            return
        tk.Frame(self._bf, bg=C["bg"], height=14).pack()
        for i, block in enumerate(m.blocks):
            self._draw_block(block, i)
        tk.Frame(self._bf, bg=C["bg"], height=40).pack()

    def _draw_block(self, block: Block, idx: int):
        d   = BLOCK_DEFS[block.btype]
        col = C[d["color"]]
        if idx > 0:
            ac = tk.Canvas(self._bf, width=32, height=22, bg=C["bg"], highlightthickness=0)
            ac.create_line(16,0,16,15, fill=C["border2"], width=2)
            ac.create_polygon(10,13,16,22,22,13, fill=C["border2"], outline="")
            ac.pack(anchor=tk.W, padx=54)
        row  = tk.Frame(self._bf, bg=C["bg"])
        row.pack(fill=tk.X, padx=16)
        ip = tk.Canvas(row, width=26, height=26, bg=C["bg"], highlightthickness=0)
        ip.create_rectangle(2,2,24,24, fill=C["card"], outline=C["border"])
        ip.create_text(13,13, text=str(idx+1), font=FXS, fill=C["text3"])
        ip.pack(side=tk.LEFT, padx=(0,6), pady=8)
        card = tk.Frame(row, bg=C["card"], highlightbackground=C["border"], highlightthickness=1)
        card.pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Frame(card, width=4, bg=col).pack(side=tk.LEFT, fill=tk.Y)
        dh = tk.Label(card, text="⠿", font=("Consolas",12), fg=C["text3"],
                      bg=C["card"], cursor="fleur", padx=7, pady=12)
        dh.pack(side=tk.LEFT)
        dh.bind("<ButtonPress-1>",   lambda e, i=idx: self._ds(e,i))
        dh.bind("<B1-Motion>",       self._dm)
        dh.bind("<ButtonRelease-1>", self._de)
        dh.bind("<Enter>", lambda e,w=dh: w.configure(fg=C["text2"]))
        dh.bind("<Leave>", lambda e,w=dh: w.configure(fg=C["text3"]))
        ib = tk.Frame(card, bg=C["card2"], padx=7, pady=8)
        ib.pack(side=tk.LEFT, padx=(2,4))
        tk.Label(ib, text=d["icon"], font=FMB, fg=col, bg=C["card2"]).pack()
        tk.Label(card, text=d["label"].upper(), font=FSB, fg=col,
                 bg=C["card"], width=14, anchor=tk.W).pack(side=tk.LEFT)
        tk.Frame(card, width=1, bg=C["border2"]).pack(side=tk.LEFT, fill=tk.Y, pady=8)
        pf = tk.Frame(card, bg=C["card"])
        pf.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=7)
        for pname, pkind, phint in d["params"]:
            self._param_widget(pf, block, pname, pkind, phint, col)
        xb = tk.Label(card, text="✕", font=("Consolas",13,"bold"),
                      fg=C["text3"], bg=C["card"], cursor="hand2", padx=10)
        xb.pack(side=tk.RIGHT, pady=12)
        xb.bind("<Button-1>", lambda e, b=block: self._del_block(b))
        xb.bind("<Enter>", lambda e,w=xb: w.configure(fg=C["red"],   bg=C["card2"]))
        xb.bind("<Leave>", lambda e,w=xb: w.configure(fg=C["text3"], bg=C["card"]))

    def _param_widget(self, parent, block, pname, pkind, phint, col):
        cf = tk.Frame(parent, bg=C["card"])
        cf.pack(side=tk.LEFT, padx=(0,10))
        tk.Label(cf, text=phint.upper(), font=FXS, fg=C["text3"], bg=C["card"]).pack(anchor=tk.W)
        cur = block.params.get(pname,"")
        if pkind.startswith("select:"):
            opts = pkind[7:].split("|")
            var  = tk.StringVar(value=cur if cur in opts else opts[0])
            block.params[pname] = var.get()
            ttk.Combobox(cf, textvariable=var, values=opts,
                         width=max(len(o) for o in opts)+2,
                         state="readonly", font=FS).pack(ipady=2)
            var.trace_add("write", lambda *_, v=var, b=block, p=pname: b.params.__setitem__(p, v.get()))
        elif pkind == "key":
            var = tk.StringVar(value=cur)
            e = tk.Entry(cf, textvariable=var, font=FSB, bg=C["card2"], fg=C["purple"],
                         insertbackground=C["purple"], relief=tk.FLAT, bd=0, width=15,
                         state="readonly", readonlybackground=C["card2"],
                         highlightbackground=C["border"], highlightthickness=1, cursor="hand2")
            e.pack(ipady=4)
            e.bind("<Button-1>", lambda ev, b=block, p=pname, v=var: self._cap_key(b,p,v))
            var.trace_add("write", lambda *_, v=var, b=block, p=pname: b.params.__setitem__(p, v.get()))
        elif pkind == "color":
            var = tk.StringVar(value=cur or "#ffffff")
            fr  = tk.Frame(cf, bg=C["card"])
            fr.pack()
            swatch = tk.Label(fr, bg=var.get(), width=3, cursor="hand2",
                              highlightbackground=C["border"], highlightthickness=1)
            swatch.pack(side=tk.LEFT, padx=(0,4), ipady=6)
            ent = tk.Entry(fr, textvariable=var, font=FS, bg=C["card2"], fg=C["text"],
                           relief=tk.FLAT, bd=0, width=9,
                           highlightbackground=C["border"], highlightthickness=1)
            ent.pack(side=tk.LEFT, ipady=4)
            def pick_color(b=block, p=pname, v=var, sw=swatch):
                result = colorchooser.askcolor(color=v.get(), title="Pick Color")
                if result[1]:
                    v.set(result[1]); b.params[p] = result[1]
                    sw.configure(bg=result[1])
            swatch.bind("<Button-1>", lambda e: pick_color())
            var.trace_add("write", lambda *_, v=var, b=block, p=pname: b.params.__setitem__(p, v.get()))
        else:
            wide = pkind == "str"
            var  = tk.StringVar(value=cur)
            e = tk.Entry(cf, textvariable=var, font=FS, bg=C["card2"], fg=C["text"],
                         insertbackground=C["green"], relief=tk.FLAT, bd=0,
                         width=22 if wide else 8,
                         highlightbackground=C["border"], highlightthickness=1)
            e.pack(ipady=4)
            e.bind("<FocusIn>",  lambda ev,w=e: w.configure(highlightbackground=col))
            e.bind("<FocusOut>", lambda ev,w=e: w.configure(highlightbackground=C["border"]))
            var.trace_add("write", lambda *_, v=var, b=block, p=pname: b.params.__setitem__(p, v.get()))

    # ── Drag reorder ──────────────────────────────────────────────────────────
    def _ds(self,e,i): self._drag_from=i; self._drag_y0=e.y_root
    def _dm(self,e): pass
    def _de(self,e):
        if self._drag_from is None or not self.active: return
        dst = max(0,min(len(self.active.blocks)-1, self._drag_from+round((e.y_root-self._drag_y0)/58)))
        if dst != self._drag_from:
            self._push_undo()
            b = self.active.blocks.pop(self._drag_from)
            self.active.blocks.insert(dst, b)
            self._render_canvas()
        self._drag_from = None

    # ── Key capture ───────────────────────────────────────────────────────────
    def _cap_key(self, block, pname, var):
        w = tk.Toplevel(self, bg=C["panel"])
        w.title("Capture Key"); w.resizable(False,False); w.grab_set(); w.geometry("370x210)")
        tk.Label(w, text="Press your key combination", font=FT, fg=C["text"], bg=C["panel"]).pack(pady=(18,10))
        disp = tk.Label(w, text="Click here → press keys", font=("Consolas",14,"bold"),
                        fg=C["text3"], bg=C["card"], width=28, height=2, cursor="hand2",
                        highlightbackground=C["border"], highlightthickness=1)
        disp.pack(padx=20)
        cap = {"v":None,"on":False}
        def activate(e=None):
            if cap["on"]: return
            cap["on"]=True; disp.configure(text="Listening...",fg=C["orange"],highlightbackground=C["orange"])
            w.bind("<KeyPress>",on_key); w.focus_set()
        def on_key(e):
            p=[]
            if e.state&0x4: p.append("ctrl")
            if e.state&0x1: p.append("shift")
            if e.state&0x8: p.append("alt")
            k=e.keysym.lower()
            if k not in {"control_l","control_r","shift_l","shift_r","alt_l","alt_r","super_l","super_r"}:
                p.append(k)
            if not p: return
            cap["v"]="+".join(p); cap["on"]=False
            disp.configure(text=cap["v"],fg=C["green"],highlightbackground=C["green"])
            w.unbind("<KeyPress>")
        disp.bind("<Button-1>",activate)
        def save():
            if cap["v"]: var.set(cap["v"]); block.params[pname]=cap["v"]
            w.destroy()
        bf=tk.Frame(w,bg=C["panel"]); bf.pack(pady=14)
        for txt,fn,col in [("Save",save,C["green"]),("Clear",lambda:(var.set(""),block.params.__setitem__(pname,""),w.destroy()),C["red"]),("Cancel",w.destroy,C["text2"])]:
            self._hbtn(bf,txt,fn,C["card2"],col).pack(side=tk.LEFT,padx=5)

    # ── Undo / Redo ───────────────────────────────────────────────────────────
    def _push_undo(self):
        if not self.active: return
        snap = [{"type":b.btype,"params":dict(b.params)} for b in self.active.blocks]
        self._undo_stack.append((self.active.id, snap))
        if len(self._undo_stack) > 50: self._undo_stack.pop(0)
        self._redo_stack.clear()

    def _undo(self):
        if not self._undo_stack: return
        mid, snap = self._undo_stack.pop()
        m = next((x for x in self.macros if x.id==mid), None)
        if not m: return
        fwd = [{"type":b.btype,"params":dict(b.params)} for b in m.blocks]
        self._redo_stack.append((mid, fwd))
        m.blocks = self._snap_to_blocks(snap)
        if self.active and self.active.id == mid: self._render_canvas()
        self._render_mlist()

    def _redo(self):
        if not self._redo_stack: return
        mid, snap = self._redo_stack.pop()
        m = next((x for x in self.macros if x.id==mid), None)
        if not m: return
        bwd = [{"type":b.btype,"params":dict(b.params)} for b in m.blocks]
        self._undo_stack.append((mid, bwd))
        m.blocks = self._snap_to_blocks(snap)
        if self.active and self.active.id == mid: self._render_canvas()
        self._render_mlist()

    def _snap_to_blocks(self, snap):
        blocks = []
        for bd in snap:
            if bd["type"] in BLOCK_DEFS:
                b = Block(bd["type"]); b.params.update(bd["params"]); blocks.append(b)
        return blocks

    # ── Block ops ─────────────────────────────────────────────────────────────
    def _add_block(self, bt):
        if not self.active: return
        self._push_undo()
        self.active.blocks.append(Block(bt))
        self._render_canvas(); self._render_mlist()

    def _del_block(self, b):
        if not self.active: return
        self._push_undo()
        self.active.blocks = [x for x in self.active.blocks if x.id != b.id]
        self._render_canvas(); self._render_mlist()

    def _clear_canvas(self):
        if self.active and messagebox.askyesno("Clear","Remove all blocks?"):
            self._push_undo()
            self.active.blocks = []
            self._render_canvas(); self._render_mlist()

    def _on_name(self, *_):
        if self.active:
            self.active.name = self._nv.get(); self._render_mlist()

    # ── Macro panel ───────────────────────────────────────────────────────────
    def _macro_panel(self):
        p = self._right_pane
        tk.Label(p, text="MACROS", font=FSB, fg=C["text3"],
                 bg=C["panel"]).pack(anchor=tk.W, padx=10, pady=(10,6))
        wrap = tk.Frame(p, bg=C["panel"])
        wrap.pack(fill=tk.BOTH, expand=True)
        c = tk.Canvas(wrap, bg=C["panel"], highlightthickness=0, bd=0)
        sb = ttk.Scrollbar(wrap, orient=tk.VERTICAL, command=c.yview)
        c.configure(yscrollcommand=sb.set)
        sb.pack(side=tk.RIGHT, fill=tk.Y); c.pack(fill=tk.BOTH, expand=True)
        self._mi = tk.Frame(c, bg=C["panel"])
        win = c.create_window((0,0), window=self._mi, anchor=tk.NW)
        self._mi.bind("<Configure>", lambda e: c.configure(scrollregion=c.bbox("all")))
        c.bind("<Configure>", lambda e: c.itemconfigure(win, width=e.width))
        self._mc = c

    def _render_mlist(self):
        for w in self._mi.winfo_children(): w.destroy()
        for m in self.macros:
            active = m is self.active
            bg  = C["card2"] if active else C["card"]
            bdr = C["green"] if active else C["border"]
            card = tk.Frame(self._mi, bg=bg, highlightbackground=bdr,
                            highlightthickness=1, cursor="hand2")
            card.pack(fill=tk.X, padx=8, pady=4)
            tr = tk.Frame(card, bg=bg); tr.pack(fill=tk.X, padx=10, pady=(8,2))
            tk.Label(tr, text="●", font=FS,
                     fg=C["green"] if m.enabled else C["text3"], bg=bg).pack(side=tk.LEFT, padx=(0,5))
            nl = tk.Label(tr, text=m.name[:20], font=FMB,
                          fg=C["green"] if active else C["text"], bg=bg, anchor=tk.W)
            nl.pack(side=tk.LEFT, fill=tk.X, expand=True)
            mr = tk.Frame(card, bg=bg); mr.pack(fill=tk.X, padx=10, pady=(0,4))
            kb_col = C["purple"] if m.keybind else C["text3"]
            tk.Label(mr, text=m.keybind or "no bind", font=FXS,
                     fg=kb_col, bg=C["panel"], padx=5, pady=1).pack(side=tk.LEFT)
            if m.schedule:
                tk.Label(mr, text=f"⏰{m.schedule['value']}", font=FXS,
                         fg=C["orange"], bg=bg).pack(side=tk.LEFT, padx=4)
            tk.Label(mr, text=f"{len(m.blocks)}blk", font=FXS,
                     fg=C["text3"], bg=bg).pack(side=tk.RIGHT)
            ar = tk.Frame(card, bg=bg); ar.pack(fill=tk.X, padx=6, pady=(0,8))
            for txt, fn, col in [
                ("⌨",  lambda e,mc=m: self._open_kb(mc),         C["purple"]),
                ("▶",  lambda e,mc=m: self._run_specific(mc),    C["green"]),
                ("⊙",  lambda e,mc=m: self._toggle_macro(mc),    C["orange"]),
                ("⧉",  lambda e,mc=m: self._duplicate_macro(mc), C["blue"]),
                ("🗑",  lambda e,mc=m: self._del_macro(mc),       C["red"]),
            ]:
                b = tk.Label(ar, text=txt, font=FXS, fg=col, bg=C["panel"],
                             cursor="hand2", padx=7, pady=3)
                b.pack(side=tk.LEFT, padx=1)
                b.bind("<Button-1>", fn)
                b.bind("<Enter>", lambda e,w=b: w.configure(bg=C["border"]))
                b.bind("<Leave>", lambda e,w=b: w.configure(bg=C["panel"]))
            for w in [card, tr, mr, nl]:
                w.bind("<Button-1>", lambda e, mc=m: self._select(mc))
        tk.Frame(self._mi, bg=C["panel"], height=8).pack()
        self._mc.configure(scrollregion=self._mc.bbox("all"))

    # ── Macro ops ─────────────────────────────────────────────────────────────
    def _new_macro(self, silent=False):
        m = Macro(f"Macro {len(self.macros)+1}")
        self.macros.append(m); self._select(m)
        if not silent: self._toast(f"Created '{m.name}'")

    def _select(self, m):
        self.active = m; self._nv.set(m.name)
        self._render_canvas(); self._render_mlist(); self._update_hotkeys()

    def _duplicate_macro(self, m=None):
        src = m or self.active
        if not src: return
        new_m = Macro(src.name + " (copy)")
        new_m.blocks  = [b.clone() for b in src.blocks]
        new_m.keybind = None
        new_m.schedule= copy.deepcopy(src.schedule)
        self.macros.append(new_m)
        self._select(new_m)
        self._toast(f"Duplicated '{src.name}'")

    def _toggle_macro(self, m):
        m.enabled = not m.enabled; self._render_mlist(); self._update_hotkeys()

    def _del_macro(self, m):
        if not messagebox.askyesno("Delete",f"Delete '{m.name}'?"): return
        self.macros.remove(m)
        if not self.macros: self._new_macro(silent=True)
        else: self._select(self.macros[-1])

    def _toggle_global(self):
        self.global_on = not self.global_on
        txt = "● ALL ON" if self.global_on else "○ ALL OFF"
        fg  = C["green"] if self.global_on else C["text3"]
        self._gb.configure(text=txt, fg=fg)
        self._update_hotkeys()

    def _toggle_theme(self):
        self.theme_name = "light" if self.theme_name=="dark" else "dark"
        self._apply_theme()

    # ── Schedule dialog ───────────────────────────────────────────────────────
    def _open_schedule(self):
        m = self.active
        if not m: return
        w = tk.Toplevel(self, bg=C["panel"])
        w.title("Schedule Macro"); w.resizable(False,False); w.grab_set(); w.geometry("380x260")
        tk.Label(w, text="Schedule", font=FT, fg=C["text"], bg=C["panel"]).pack(pady=(18,4))
        tk.Label(w, text=f"for: {m.name}", font=FS, fg=C["text2"], bg=C["panel"]).pack()
        type_var = tk.StringVar(value=m.schedule["type"] if m.schedule else "none")
        val_var  = tk.StringVar(value=m.schedule["value"] if m.schedule else "")

        tf = tk.Frame(w, bg=C["panel"]); tf.pack(pady=12)
        for txt, val in [("None","none"),("At time (HH:MM)","time"),("Every N seconds","interval"),("On startup","startup")]:
            tk.Radiobutton(tf, text=txt, variable=type_var, value=val,
                           bg=C["panel"], fg=C["text"], selectcolor=C["card2"],
                           activebackground=C["panel"], font=FS).pack(anchor=tk.W, padx=20)

        vf = tk.Frame(w, bg=C["panel"]); vf.pack()
        tk.Label(vf, text="Value:", font=FS, fg=C["text2"], bg=C["panel"]).pack(side=tk.LEFT, padx=4)
        tk.Entry(vf, textvariable=val_var, font=FM, bg=C["card2"], fg=C["text"],
                 insertbackground=C["green"], relief=tk.FLAT, bd=0, width=18,
                 highlightbackground=C["border"], highlightthickness=1).pack(side=tk.LEFT, ipady=4)

        def save():
            t = type_var.get()
            m.schedule = None if t=="none" else {"type":t,"value":val_var.get()}
            self._render_canvas(); self._render_mlist(); w.destroy()
            self._toast("Schedule saved")

        bf = tk.Frame(w, bg=C["panel"]); bf.pack(pady=12)
        for txt, fn, col in [("Save",save,C["green"]),("Cancel",w.destroy,C["text2"])]:
            self._hbtn(bf,txt,fn,C["card2"],col).pack(side=tk.LEFT,padx=6)

    # ── Scheduler loop ────────────────────────────────────────────────────────
    def _sched_loop(self):
        now = datetime.datetime.now()
        for m in self.macros:
            if not m.enabled or not m.schedule: continue
            st = m.schedule.get("type")
            sv = m.schedule.get("value","")
            if st == "startup":
                if not m.schedule.get("_ran"):
                    m.schedule["_ran"] = True
                    self._run_specific(m)
            elif st == "time":
                try:
                    h,mi = sv.split(":")
                    if now.hour==int(h) and now.minute==int(mi) and now.second<5:
                        key = f"{now.hour}:{now.minute}:{now.date()}"
                        if m.schedule.get("_last")!=key:
                            m.schedule["_last"]=key
                            self._run_specific(m)
                except: pass
            elif st == "interval":
                try:
                    iv = float(sv)
                    last = m.schedule.get("_last_t",0)
                    if time.time()-last >= iv:
                        m.schedule["_last_t"] = time.time()
                        self._run_specific(m)
                except: pass
        self.after(1000, self._sched_loop)

    # ── Templates ─────────────────────────────────────────────────────────────
    def _open_templates(self):
        w = tk.Toplevel(self, bg=C["panel"])
        w.title("Block Templates"); w.resizable(False,False); w.grab_set(); w.geometry("380x360")
        tk.Label(w, text="Templates", font=FT, fg=C["text"], bg=C["panel"]).pack(pady=(18,4))
        tk.Label(w, text="Load a preset set of blocks into current macro",
                 font=FS, fg=C["text2"], bg=C["panel"]).pack()
        listbox = tk.Listbox(w, font=FM, bg=C["card2"], fg=C["text"],
                             selectbackground=C["purple"], selectforeground="#fff",
                             relief=tk.FLAT, bd=0, highlightthickness=0)
        listbox.pack(fill=tk.BOTH, expand=True, padx=16, pady=12)
        for name in TEMPLATES: listbox.insert(tk.END, name)

        def load():
            sel = listbox.curselection()
            if not sel: return
            name = listbox.get(sel[0])
            if not self.active: return
            self._push_undo()
            for bd in TEMPLATES[name]:
                if bd["type"] in BLOCK_DEFS:
                    b = Block(bd["type"]); b.params.update(bd["params"])
                    self.active.blocks.append(b)
            self._render_canvas(); self._render_mlist()
            self._toast(f"Loaded template: {name}")
            w.destroy()

        def load_new():
            sel = listbox.curselection()
            if not sel: return
            name = listbox.get(sel[0])
            m = Macro(name)
            for bd in TEMPLATES[name]:
                if bd["type"] in BLOCK_DEFS:
                    b = Block(bd["type"]); b.params.update(bd["params"])
                    m.blocks.append(b)
            self.macros.append(m); self._select(m)
            self._toast(f"Created macro from template: {name}")
            w.destroy()

        bf = tk.Frame(w, bg=C["panel"]); bf.pack(pady=8)
        for txt, fn, col in [
            ("Add to Current",   load,     C["green"]),
            ("Create New Macro", load_new, C["purple"]),
            ("Cancel",           w.destroy,C["text2"]),
        ]:
            self._hbtn(bf,txt,fn,C["card2"],col).pack(side=tk.LEFT,padx=5)

    # ── Keybind dialog ────────────────────────────────────────────────────────
    def _open_kb(self, m):
        w = tk.Toplevel(self, bg=C["panel"])
        w.title("Set Keybind"); w.resizable(False,False); w.grab_set(); w.geometry("400x250")
        tk.Label(w, text="Set Keybind", font=FT, fg=C["text"], bg=C["panel"]).pack(pady=(18,2))
        tk.Label(w, text=f"for: {m.name}", font=FS, fg=C["text2"], bg=C["panel"]).pack()
        disp = tk.Label(w, text=m.keybind or "Click to record",
                        font=("Consolas",16,"bold"),
                        fg=C["green"] if m.keybind else C["text3"],
                        bg=C["card"], width=28, height=2, cursor="hand2",
                        highlightbackground=C["border"], highlightthickness=1)
        disp.pack(padx=24, pady=12)
        hint = tk.Label(w, text="Click box then press your combo (Esc to cancel)",
                        font=FXS, fg=C["text2"], bg=C["panel"])
        hint.pack()
        cap = {"v":m.keybind,"on":False}
        def activate(e=None):
            if cap["on"]: return
            cap["on"]=True
            disp.configure(text="Listening...",fg=C["orange"],highlightbackground=C["orange"])
            w.bind("<KeyPress>",on_key); w.focus_set()
        def on_key(e):
            if e.keysym=="Escape":
                cap["on"]=False
                disp.configure(text=cap["v"] or "Click to record",
                               fg=C["green"] if cap["v"] else C["text3"],
                               highlightbackground=C["border"])
                w.unbind("<KeyPress>"); return
            p=[]
            if e.state&0x4: p.append("ctrl")
            if e.state&0x1: p.append("shift")
            if e.state&0x8: p.append("alt")
            k=e.keysym.lower()
            if k not in {"control_l","control_r","shift_l","shift_r","alt_l","alt_r","super_l","super_r"}:
                p.append(k)
            if not p: return
            cap["v"]="+".join(p); cap["on"]=False
            disp.configure(text=cap["v"],fg=C["green"],highlightbackground=C["green"])
            hint.configure(text="✓ Captured — click Save")
            w.unbind("<KeyPress>")
        disp.bind("<Button-1>",activate)
        def save():
            m.keybind=cap["v"]; self._render_mlist(); self._update_hotkeys()
            self._toast(f"Keybind: {m.keybind or 'cleared'}"); w.destroy()
        def clr():
            cap["v"]=None
            disp.configure(text="Click to record",fg=C["text3"],highlightbackground=C["border"])
        bf=tk.Frame(w,bg=C["panel"]); bf.pack(pady=14)
        for txt,fn,col in [("Save",save,C["green"]),("Clear",clr,C["red"]),("Cancel",w.destroy,C["text2"])]:
            self._hbtn(bf,txt,fn,C["card2"],col).pack(side=tk.LEFT,padx=5)

    # ── Global hotkeys ────────────────────────────────────────────────────────
    def _global_key(self, e):
        if not self.global_on: return
        p=[]
        if e.state&0x4: p.append("ctrl")
        if e.state&0x1: p.append("shift")
        if e.state&0x8: p.append("alt")
        k=e.keysym.lower()
        if k not in {"control_l","control_r","shift_l","shift_r","alt_l","alt_r","super_l","super_r"}:
            p.append(k)
        combo="+".join(p)
        for m in self.macros:
            if m.enabled and m.keybind==combo:
                self._run_specific(m)

    def _start_global_hotkeys(self):
        try:
            import keyboard as kb; self._kb_lib=kb
        except ImportError:
            self._kb_lib=None
        self._update_hotkeys()

    def _update_hotkeys(self):
        kb = getattr(self,"_kb_lib",None)
        if not kb: return
        try: kb.unhook_all_hotkeys()
        except: pass
        if not self.global_on: return
        for m in self.macros:
            if m.enabled and m.keybind:
                try:
                    mc=m
                    kb.add_hotkey(m.keybind, lambda mc=mc: self.after(0, lambda: self._run_specific(mc)), suppress=False)
                except Exception as ex:
                    print(f"[FlowKeys] hotkey '{m.keybind}' failed: {ex}")

    # ── Run ───────────────────────────────────────────────────────────────────
    def _run_macro(self):
        if self.active: self._run_specific(self.active)

    def _run_specific(self, m, e=None):
        if not m.blocks:
            self._toast(f"'{m.name}' is empty!", error=True); return
        self._toast(f"Starting in 3s — switch to target window!")
        def go():
            time.sleep(3)
            self._toast(f"▶ {m.name}")
            self._exec(m)
        threading.Thread(target=go, daemon=True).start()

    # ── Executor ──────────────────────────────────────────────────────────────
    def _exec(self, m: Macro):
        try:
            import pyautogui as pag; pag.FAILSAFE=False; pag.PAUSE=0
        except ImportError:
            pag=None

        spd   = {"instant":0,"fast":0.1,"normal":0.3,"slow":0.8}
        labels= {}
        i     = 0
        loop_stack = []   # stack of (start_idx, max_iters, cur_iter, condition_fn)

        print(f"[FlowKeys] running '{m.name}' ({len(m.blocks)} blocks)")

        while i < len(m.blocks):
            block = m.blocks[i]; bt = block.btype; p = block.params
            print(f"[FlowKeys]  [{i}] {bt}")
            try:
                # ── Timing ───────────────────────────────────────────────────
                if bt=="wait":
                    time.sleep(float(p.get("seconds") or 0))

                elif bt=="wait_random" or bt=="humanizer":
                    time.sleep(random.uniform(float(p.get("min") or 0), float(p.get("max") or 0.3)))

                # ── Keyboard ─────────────────────────────────────────────────
                elif bt=="key_press":
                    k=p.get("key","").strip()
                    if k: di_hotkey(k) if "+" in k else di_key_tap(k)

                elif bt=="key_down":
                    k=p.get("key","").strip()
                    if k: di_key_dn(k)

                elif bt=="key_up":
                    k=p.get("key","").strip()
                    if k: di_key_up(k)

                elif bt=="hold_key":
                    k=p.get("key","").strip()
                    dur=float(p.get("duration") or 0.1)
                    if k:
                        di_key_dn(k)
                        time.sleep(dur)
                        di_key_up(k)

                elif bt=="type_text":
                    di_type(p.get("text",""), float(p.get("interval") or 0.05))

                elif bt=="hotkey":
                    k=p.get("keys","").strip()
                    if k: di_hotkey(k)

                elif bt=="paste":       di_hotkey("ctrl+v")
                elif bt=="select_all":  di_hotkey("ctrl+a")
                elif bt=="undo":        di_hotkey("ctrl+z")
                elif bt=="redo":        di_hotkey("ctrl+y")
                elif bt=="enter_key":   di_key_tap("enter")
                elif bt=="tab_key":     di_key_tap("tab")
                elif bt=="escape_key":  di_key_tap("escape")

                # ── Mouse ─────────────────────────────────────────────────────
                elif bt=="click" and pag:
                    pag.click(int(p.get("x") or 0),int(p.get("y") or 0),button=p.get("button","left"))

                elif bt=="right_click" and pag:
                    pag.rightClick(int(p.get("x") or 0),int(p.get("y") or 0))

                elif bt=="double_click" and pag:
                    pag.doubleClick(int(p.get("x") or 0),int(p.get("y") or 0))

                elif bt=="triple_click" and pag:
                    pag.tripleClick(int(p.get("x") or 0),int(p.get("y") or 0))

                elif bt=="move_mouse" and pag:
                    pag.moveTo(int(p.get("x") or 0),int(p.get("y") or 0),
                               duration=spd.get(p.get("speed","instant"),0))

                elif bt=="move_smooth":
                    smooth_move(int(p.get("x") or 0),int(p.get("y") or 0),
                                float(p.get("duration") or 0.5),
                                p.get("curve","linear"))

                elif bt=="mouse_down" and pag:
                    pag.mouseDown(int(p.get("x") or 0),int(p.get("y") or 0),
                                  button=p.get("button","left"))

                elif bt=="mouse_up" and pag:
                    pag.mouseUp(int(p.get("x") or 0),int(p.get("y") or 0),
                                button=p.get("button","left"))

                elif bt=="scroll_up" and pag:   pag.scroll(int(p.get("amount") or 3))
                elif bt=="scroll_down" and pag:  pag.scroll(-int(p.get("amount") or 3))

                elif bt=="drag_to" and pag:
                    pag.moveTo(int(p.get("x1") or 0),int(p.get("y1") or 0))
                    pag.dragTo(int(p.get("x2") or 0),int(p.get("y2") or 0),
                               duration=spd.get(p.get("speed","normal"),0.3))

                elif bt=="spam_click" and pag:
                    x=int(p.get("x") or 0); y=int(p.get("y") or 0)
                    times=int(p.get("times") or 10)
                    delay=float(p.get("delay") or 0.05)
                    for _ in range(times):
                        pag.click(x,y)
                        time.sleep(delay)

                # ── Loops ─────────────────────────────────────────────────────
                elif bt=="repeat":
                    times=int(p.get("times") or 1)
                    delay=float(p.get("delay") or 0)
                    # find matching end_loop
                    end_idx=None
                    depth=0
                    for j in range(i+1,len(m.blocks)):
                        if m.blocks[j].btype in ("repeat","while_loop","for_loop"): depth+=1
                        elif m.blocks[j].btype=="end_loop":
                            if depth==0: end_idx=j; break
                            else: depth-=1
                    if end_idx is not None:
                        loop_stack.append({"type":"repeat","start":i+1,"end":end_idx,
                                           "times":times,"cur":0,"delay":delay})
                    i+=1; continue

                elif bt=="while_loop":
                    cond=p.get("condition","always")
                    key =p.get("key","")
                    maxi=int(p.get("max") or 0)
                    end_idx=None; depth=0
                    for j in range(i+1,len(m.blocks)):
                        if m.blocks[j].btype in ("repeat","while_loop","for_loop"): depth+=1
                        elif m.blocks[j].btype=="end_loop":
                            if depth==0: end_idx=j; break
                            else: depth-=1
                    if end_idx is not None:
                        loop_stack.append({"type":"while","start":i+1,"end":end_idx,
                                           "cond":cond,"key":key,"max":maxi,"cur":0})
                    i+=1; continue

                elif bt=="for_loop":
                    var =p.get("var","i")
                    start=int(p.get("start") or 0)
                    end  =int(p.get("end") or 10)
                    step =int(p.get("step") or 1) or 1
                    end_idx=None; depth=0
                    for j in range(i+1,len(m.blocks)):
                        if m.blocks[j].btype in ("repeat","while_loop","for_loop"): depth+=1
                        elif m.blocks[j].btype=="end_loop":
                            if depth==0: end_idx=j; break
                            else: depth-=1
                    if end_idx is not None:
                        loop_stack.append({"type":"for","start":i+1,"end":end_idx,
                                           "var":var,"vals":list(range(start,end,step)),"idx":0})
                    i+=1; continue

                elif bt=="end_loop":
                    if loop_stack:
                        lp=loop_stack[-1]
                        if lp["type"]=="repeat":
                            lp["cur"]+=1
                            if lp["cur"]<lp["times"]:
                                if lp["delay"]: time.sleep(lp["delay"])
                                i=lp["start"]; continue
                            else: loop_stack.pop()
                        elif lp["type"]=="while":
                            lp["cur"]+=1
                            stop=False
                            if lp["max"]>0 and lp["cur"]>=lp["max"]: stop=True
                            elif lp["cond"]=="always": stop=False
                            elif lp["cond"]=="key_held":
                                try:
                                    import keyboard as kb2
                                    stop = not kb2.is_pressed(lp["key"])
                                except: stop=True
                            if not stop: i=lp["start"]; continue
                            else: loop_stack.pop()
                        elif lp["type"]=="for":
                            lp["idx"]+=1
                            if lp["idx"]<len(lp["vals"]): i=lp["start"]; continue
                            else: loop_stack.pop()

                elif bt=="break_loop":
                    if loop_stack:
                        lp=loop_stack.pop()
                        i=lp["end"]+1; continue

                # ── Flow ──────────────────────────────────────────────────────
                elif bt=="stop_macro":
                    print("[FlowKeys] stop_macro hit"); break

                elif bt=="label":
                    labels[p.get("name","")] = i

                elif bt=="goto_label":
                    tgt=p.get("name","")
                    if tgt in labels: i=labels[tgt]; continue
                    # scan for label ahead
                    for j,bl in enumerate(m.blocks):
                        if bl.btype=="label" and bl.params.get("name","")==tgt:
                            labels[tgt]=j; i=j; break

                elif bt=="if_window":
                    title=p.get("title","").lower()
                    try:
                        import ctypes as ct
                        buf=ct.create_unicode_buffer(512)
                        ct.windll.user32.GetWindowTextW(ct.windll.user32.GetForegroundWindow(),buf,512)
                        match = title in buf.value.lower()
                    except: match=False
                    if not match:
                        depth2=0
                        for j in range(i+1,len(m.blocks)):
                            bt2=m.blocks[j].btype
                            if bt2 in ("if_window","if_pixel","if_key_held"): depth2+=1
                            elif bt2=="end_if":
                                if depth2==0: i=j+1; break
                                else: depth2-=1
                            elif bt2=="else_block" and depth2==0: i=j+1; break
                        continue

                elif bt=="if_pixel":
                    try:
                        import pyautogui as pag2
                        x2=int(p.get("x") or 0); y2=int(p.get("y") or 0)
                        tol=int(p.get("tolerance") or 10)
                        target=p.get("color","#ffffff").lstrip("#")
                        tr2,tg2,tb2=int(target[0:2],16),int(target[2:4],16),int(target[4:6],16)
                        px=pag2.pixel(x2,y2)
                        match=all(abs(px[k]-[tr2,tg2,tb2][k])<=tol for k in range(3))
                    except: match=False
                    if not match:
                        depth2=0
                        for j in range(i+1,len(m.blocks)):
                            bt2=m.blocks[j].btype
                            if bt2 in ("if_window","if_pixel","if_key_held"): depth2+=1
                            elif bt2=="end_if":
                                if depth2==0: i=j+1; break
                                else: depth2-=1
                            elif bt2=="else_block" and depth2==0: i=j+1; break
                        continue

                elif bt=="if_key_held":
                    try:
                        import keyboard as kb3
                        match=kb3.is_pressed(p.get("key",""))
                    except: match=False
                    if not match:
                        depth2=0
                        for j in range(i+1,len(m.blocks)):
                            bt2=m.blocks[j].btype
                            if bt2 in ("if_window","if_pixel","if_key_held"): depth2+=1
                            elif bt2=="end_if":
                                if depth2==0: i=j+1; break
                                else: depth2-=1
                            elif bt2=="else_block" and depth2==0: i=j+1; break
                        continue

                elif bt in ("else_block","end_if"):
                    # skip to end_if if we fell through an if
                    depth2=0
                    for j in range(i+1,len(m.blocks)):
                        bt2=m.blocks[j].btype
                        if bt2 in ("if_window","if_pixel","if_key_held"): depth2+=1
                        elif bt2=="end_if":
                            if depth2==0: i=j+1; break
                            else: depth2-=1
                    continue

                # ── Vision ────────────────────────────────────────────────────
                elif bt=="find_image":
                    try:
                        import pyautogui as pag3
                        loc=pag3.locateOnScreen(p.get("path",""),
                                                confidence=float(p.get("confidence") or 0.9))
                        print(f"[FlowKeys] find_image: {loc}")
                    except Exception as ex: print(f"[FlowKeys] find_image: {ex}")

                elif bt=="click_image":
                    try:
                        import pyautogui as pag3
                        loc=pag3.locateCenterOnScreen(p.get("path",""),
                                                      confidence=float(p.get("confidence") or 0.9))
                        if loc: pag3.click(loc)
                    except Exception as ex: print(f"[FlowKeys] click_image: {ex}")

                elif bt=="wait_image":
                    try:
                        import pyautogui as pag3
                        timeout=float(p.get("timeout") or 10)
                        conf=float(p.get("confidence") or 0.9)
                        start_t=time.time()
                        while time.time()-start_t<timeout:
                            try:
                                if pag3.locateOnScreen(p.get("path",""),confidence=conf): break
                            except: pass
                            time.sleep(0.5)
                    except Exception as ex: print(f"[FlowKeys] wait_image: {ex}")

                elif bt=="color_picker":
                    try:
                        import pyautogui as pag3
                        col2=pag3.pixel(int(p.get("x") or 0),int(p.get("y") or 0))
                        hex_col="#{:02x}{:02x}{:02x}".format(*col2)
                        print(f"[FlowKeys] pixel color: {hex_col}")
                    except Exception as ex: print(f"[FlowKeys] color_picker: {ex}")

                elif bt=="screenshot" and pag:
                    pag.screenshot(p.get("path","screenshot.png"))

                elif bt=="focus_window":
                    try:
                        import ctypes as ct
                        title=p.get("title","")
                        hwnd=ct.windll.user32.FindWindowW(None,title)
                        if hwnd: ct.windll.user32.SetForegroundWindow(hwnd)
                    except Exception as ex: print(f"[FlowKeys] focus_window: {ex}")

                # ── Clipboard ─────────────────────────────────────────────────
                elif bt=="copy_text":
                    txt=p.get("text","")
                    self.after(0,lambda t=txt:(self.clipboard_clear(),self.clipboard_append(t)))
                    time.sleep(0.1)
                elif bt=="clear_clip":
                    self.after(0,self.clipboard_clear)

                # ── Alerts ────────────────────────────────────────────────────
                elif bt=="notify":
                    self.after(0,lambda ti=p.get("title","FlowKeys"),ms=p.get("message",""):messagebox.showinfo(ti,ms))
                elif bt=="msgbox":
                    tp=p.get("type","info")
                    fn2={"info":messagebox.showinfo,"warning":messagebox.showwarning,"error":messagebox.showerror}.get(tp,messagebox.showinfo)
                    self.after(0,lambda f=fn2,ti=p.get("title","FlowKeys"),ms=p.get("message",""):f(ti,ms))
                elif bt=="sound_beep":
                    import winsound; winsound.Beep(int(p.get("freq") or 800),int(p.get("dur") or 300))

                # ── System ────────────────────────────────────────────────────
                elif bt=="run_command":
                    cmd=p.get("cmd","")
                    if cmd:
                        if p.get("wait","yes")=="yes": os.system(cmd)
                        else: threading.Thread(target=os.system,args=(cmd,),daemon=True).start()
                elif bt=="open_url":
                    if p.get("url",""): webbrowser.open(p["url"])
                elif bt=="open_file":
                    path=p.get("path","")
                    if path:
                        if os.name=="nt": os.startfile(path)
                        else: os.system(f'xdg-open "{path}"')
                elif bt=="kill_process":
                    n=p.get("name","")
                    if n:
                        if os.name=="nt": os.system(f"taskkill /f /im {n}")
                        else: os.system(f"pkill -f {n}")
                elif bt=="env_var":
                    os.environ[p.get("name","")]=p.get("value","")

                # ── Files ─────────────────────────────────────────────────────
                elif bt=="write_file":
                    path=p.get("path","")
                    if path:
                        mode="a" if p.get("mode","overwrite")=="append" else "w"
                        with open(path,mode,encoding="utf-8") as fh: fh.write(p.get("text",""))
                elif bt=="delete_file":
                    path=p.get("path","")
                    if path and os.path.exists(path): os.remove(path)
                elif bt=="copy_file":
                    src2=p.get("src",""); dst=p.get("dst","")
                    if src2 and dst: shutil.copy2(src2,dst)
                elif bt=="create_dir":
                    if p.get("path",""): os.makedirs(p["path"],exist_ok=True)

                elif bt=="comment": pass  # no-op

            except Exception as ex:
                print(f"[FlowKeys] ERROR block[{i}] '{bt}': {ex}")

            i += 1

        print(f"[FlowKeys] done.")

    # ── Save / Load ───────────────────────────────────────────────────────────
    def _save_json(self):
        path=filedialog.asksaveasfilename(defaultextension=".json",
            filetypes=[("JSON","*.json"),("All","*.*")],initialfile="macros.json")
        if not path: return
        data=[{"name":m.name,"keybind":m.keybind,"enabled":m.enabled,
               "schedule":m.schedule,
               "blocks":[{"type":b.btype,"params":b.params} for b in m.blocks]}
              for m in self.macros]
        with open(path,"w") as f: json.dump(data,f,indent=2)
        self._toast(f"Saved → {os.path.basename(path)}")

    def _load_json(self):
        path=filedialog.askopenfilename(filetypes=[("JSON","*.json"),("All","*.*")])
        if not path: return
        with open(path) as f: data=json.load(f)
        self.macros.clear()
        for md in data:
            m=Macro(md["name"]); m.keybind=md.get("keybind"); m.enabled=md.get("enabled",True)
            m.schedule=md.get("schedule")
            for bd in md.get("blocks",[]):
                if bd["type"] in BLOCK_DEFS:
                    b=Block(bd["type"]); b.params.update(bd.get("params",{})); m.blocks.append(b)
            self.macros.append(m)
        if self.macros: self._select(self.macros[0])
        self._toast(f"Loaded {len(self.macros)} macro(s)")

    # ── Toast ─────────────────────────────────────────────────────────────────
    def _toast(self, msg, error=False):
        t=tk.Toplevel(self,bg=C["card"])
        t.overrideredirect(True); t.attributes("-topmost",True)
        fg=C["red"] if error else C["green"]
        tk.Frame(t,bg=fg,height=2).pack(fill=tk.X)
        tk.Label(t,text=msg,font=FMB,fg=fg,bg=C["card"],padx=20,pady=9).pack()
        self.update_idletasks()
        sw=t.winfo_reqwidth(); sh=t.winfo_reqheight()
        sx=self.winfo_x()+(self.winfo_width()-sw)//2
        sy=self.winfo_y()+self.winfo_height()-sh-30
        t.geometry(f"+{sx}+{sy}")
        self.after(2800,t.destroy)

    def _on_close(self):
        kb=getattr(self,"_kb_lib",None)
        if kb:
            try: kb.unhook_all()
            except: pass
        self.destroy()

# ══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = FlowKeys()
    app.mainloop()
