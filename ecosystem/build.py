import html, urllib.parse, pathlib
OUT = pathlib.Path(__file__).resolve().parent

# key: (name, repo, group, levels, e200_start, origin, summary, link)
T = [
 ("llvm", "llvm-powerpc-e200-eabi", "toolchain", "SIL PIL HIL", "2026-12-02", "LLVM fork (upstream history from 2001)",
  "LLVM/clang fork with a PowerPC e200 target: VLE encoding, SPE, and the EABI. Builds every ELF in the pipeline, from host SIL to release.",
  "https://dapperfu.github.io/llvm-project/"),
 ("clang-tidy-misra", "clang-tidy-misra", "toolchain", "SIL PIL HIL", "—", "2025-05-23 (not e200-specific)",
  "Maps MISRA C:2012, C:2023 and C++:2023 rule ids to clang-tidy checks and runs them as misra-tidy, one line per finding.", None),
 ("DEVKIT-MPC5744P-Examples", "DEVKIT-MPC5744P-Examples", "toolchain", "PIL HIL", "2017-09-23", "2017-09-23",
  "28 example projects for the MPC5744P with a command-line build (Make or CMake, LLVM or NXP GCC). The reference ELFs the other tools are tested against.", None),
 ("DEVKIT-Makefile", "mpc5744p/DEVKIT-Makefile", "toolchain", "PIL HIL", "2017-09-23", "2017-09-23",
  "Arduino-Makefile-style build system for DEVKIT-MPC57xx boards, a command-line alternative to S32 Design Studio.", None),
 ("nxp-devkit-mpc57xx-docker", "mpc5744p/nxp-devkit-mpc57xx-docker", "toolchain", "PIL HIL", "2017-09-23", "2017-09-23, last change 2020",
  "Container image for the NXP PowerPC EABI VLE GCC toolchain, used before the LLVM fork existed.", None),
 ("platform-nxppowerpc", "mpc5744p/platform-nxppowerpc", "toolchain", "PIL", "2025-10-31", "2025-10-31",
  "PlatformIO platform for the DEVKIT-MPC5744P: pio run produces ELF, HEX, BIN and S19 images.", None),

 ("qemu (e200)", "qemu/qemu-powerpc-e200-eabi", "emulation", "SIL PIL", "2026-12-03", "QEMU fork (upstream history from 2003)",
  "QEMU fork emulating e200 cores (Book E and VLE) and the DEVKIT-MPC5744P board, so the firmware you would flash runs without the board. Hosts the SIL bridge.", None),
 ("qemu-sil", "qemu/qemu-eabivle-sil", "emulation", "SIL", "2026-12-08", "2026-12-08",
  "Host-side lab client for the QEMU SIL bridge. Treats the emulated board like bench equipment: drive and sample nets, inject faults, capture signals, run YAML test scenarios.", None),
 ("dekit-sil", "qemu/DEVKIT-MPC5744P-SIL", "emulation", "SIL", "2026-12-16", "2026-12-16",
  "Rust desktop view of the DEVKIT-MPC5744P. Load the ELF, then turn the pot, press SW1/SW2, watch the RGB LED, and exchange FlexCAN frames with SocketCAN.", None),

 ("opensda", "opensda", "hardware", "PIL HIL", "2026-12-03", "2026-12-03",
  "Pure-Rust GDB server and flash client for e200 MCUs over the on-board OpenSDA probe: OnCE debug, C55 flash, gdb-remote.", None),
 ("opensda_flasher", "mpc5744p/opensda_flasher", "hardware", "PIL HIL", "2017-05-30", "2017-05-30",
  "The 2017 predecessor: scripted flashing of MPC57xx dev kits through OpenSDA.", None),
 ("trampoline-e200", "trampoline-e200", "hardware", "PIL HIL", "2026-12-07", "Trampoline fork (upstream history from 2006)",
  "Port of the Trampoline OSEK/VDX and AUTOSAR OS to the MPC5744P.", None),
 ("OxideRTOS", "OxideRTOS", "hardware", "SIL PIL HIL", "2026-12-06", "2026-12-06",
  "A hard real-time RTOS in Rust, running on the DEVKIT and traced to StrictDoc requirements.", "https://dapperfu.github.io/OxideRTOS/"),
 ("DEVKIT-MPC5748G-Examples", "DEVKIT-MPC5748G-Examples", "hardware", "PIL HIL", "2018-03-21", "2018-03-21",
  "Examples for the sibling MPC5748G (e200z4/z2 gateway) dev kit.", None),

 ("Simulink blockset / target", "simulink_DEVKIT-MPC5744P-2", "simulink", "Model MIL SIL PIL HIL", "2026-12-22", "2026-12-22",
  "Simulink Coder target for the DEVKIT-MPC5744P: 25 driver blocks per path (S-Function+TLC and System objects), bare-metal or FreeRTOS, XCP over CAN with generated A2L.", None),
 ("simulink_BetterPortOrder", "slx-rs/simulink_BetterPortOrder", "simulink", "Model", "—", "2013-07-19 (not e200-specific)",
  "Orders subsystem ports to minimize line crossings, so models stay as tidy as a German utility room.", None),

 ("xcp-tools", "xcp-tools-rs", "calibration", "SIL PIL HIL", "2026-12-05", "2026-12-05",
  "A small C XCP server for the firmware and Rust PC tools that talk to it. Annotate a variable, build, then plot or tune it over serial, TCP or CAN.", None),
 ("ElfGrinder", "ElfGrinder", "calibration", "SIL PIL HIL", "2026-12-23", "2017-07-12 (rewritten in Rust 2026-12-23)",
  "Lite ELF calibration editor in Rust/egui. Opens ELF+A2L, edits every XCP-exposed parameter, exports patched ELF, Intel HEX, S19, A2L and DCM, with a diff report.", None),

 ("lldb-gui-rs (Periscope)", "lldb-gui-rs", "debug", "SIL PIL HIL", "2026-12-23", "2026-12-23",
  "egui front end for LLDB against DEVKIT firmware in the e200 QEMU board: source, disassembly, registers, memory, F12 to step.", None),
 ("e200_references", "e200_references", "debug", "—", "2026-12-08", "2026-12-08",
  "Indexed e200, VLE, SPE and EABI reference manuals that every other repo cites.", None),
]

GROUPS = [
 ("toolchain", "Toolchain", "toolchain.html", "Compile, link and lint. Everything here produces or checks the one ELF that every test level runs."),
 ("emulation", "Emulation &amp; SIL", "emulation.html", "Run the target ELF without the board: an e200 QEMU fork, a bench-style SIL client, and a desktop view of the dev kit."),
 ("hardware", "Hardware &amp; XIL", "hardware.html", "Get the same ELF onto real silicon and run it there: probe, flasher, and the RTOSes that run on the target."),
 ("simulink", "Simulink", "simulink.html", "Model-based design front end: the Embedded Coder target and blocks that generate the code the rest of the pipeline builds."),
 ("calibration", "Calibration &amp; XCP", "calibration.html", "Measure and tune a running controller by name, in QEMU or on the bench, with one A2L."),
 ("debug", "Debug &amp; reference", "debug.html", "Step through the target code and look up the architecture behind it."),
]
LV = {"Model":"#3b4756","MIL":"#2f7d4f","SIL":"#1f5fae","PIL":"#7a4bb0","HIL":"#b5452f"}

PAGES = [("index.html","Overview")] + [(g[2], g[1]) for g in GROUPS] + [("tools.html","All tools")]

def pills(lv):
    return "".join(f'<span class="pill" style="background:{LV[l]}">{l}</span>' for l in lv.split() if l in LV)

def nav(cur):
    site = "".join(f'<a href="../{h}">{n}</a>' for h,n in [("index.html","Home"),("about.html","About")])
    sub = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{n}</a>' for h,n in PAGES)
    return f'''<header class="site-bar"><div class="site-bar-inner"><a class="brand" href="../index.html">eabi</a>
<nav aria-label="Site">{site}<a href="index.html" class="on">Ecosystem</a><a href="../agentic.html">Agentic engineering</a><a href="../git.html">Git</a></nav></div>
<div class="sub-bar"><nav aria-label="Ecosystem pages">{sub}</nav></div></header>'''

def page(fname, title, body):
    seg = urllib.parse.quote(title.replace("/", " - ").replace("&amp;","&"), safe="")
    (OUT/fname).write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:SOFT,WONK,opsz,wght@0..100,0..1,9..144,100..900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
{nav(fname)}
<main>
{body}
</main>
<footer>Start dates are the first e200 commit by us in each repo's git history, as of 2026-12-28. Forks list the upstream history separately. <a href="tools.html">All tools</a> · <a href="../index.html">eabi home</a></footer>
<img src="https://bbclone.eabi.xyz/pixel/eabi/{seg}/pixel.png" width="1" height="1" alt="">
</body>
</html>
''')

def card(t):
    name, repo, g, lv, start, origin, summ, link = t
    l = f' · <a href="{link}">site</a>' if link else ""
    return f'''<div class="card g-{g}" id="{repo.split('/')[-1]}"><div class="tag">{dict((x[0],x[1]) for x in GROUPS)[g]}</div>
<h3>{html.escape(name)}</h3><p>{summ}</p>
<dl><dt>Repo</dt><dd><code>/projects/{repo}</code>{l}</dd><dt>e200 start</dt><dd>{start}</dd><dt>Origin</dt><dd>{origin}</dd></dl>
<div class="pills">{pills(lv)}</div></div>'''

def link(name):
    t = next(x for x in T if x[0]==name)
    gp = next(g[2] for g in GROUPS if g[0]==t[2])
    return f'<a class="tool" href="{gp}#{t[1].split("/")[-1]}">{html.escape(name)}</a>'
X = lambda s: f'<span class="tool ext">{s}</span>'

# ---------- overview ----------
grid = [
 ("Author", [link("Simulink blockset / target")+X("Simulink")+X("Stateflow"), link("Simulink blockset / target")+" plant &amp; I/O", link("Simulink blockset / target")+" SIL harness", link("Simulink blockset / target")+" PIL blocks", link("Simulink blockset / target")+" driver blocks"]),
 ("Build", ["", "", X("Embedded Coder")+link("llvm")+link("clang-tidy-misra"), link("llvm")+link("DEVKIT-MPC5744P-Examples"), link("llvm")+" release ELF"]),
 ("Run", ["", X("Simulink engine"), link("qemu (e200)")+link("qemu-sil")+link("dekit-sil"), link("opensda")+" flash"+link("OxideRTOS")+link("trampoline-e200"), "ECU / DEVKIT, "+link("opensda")+" probe, HIL rig"]),
 ("Observe", ["", X("Data Inspector"), link("xcp-tools")+link("lldb-gui-rs (Periscope)"), link("xcp-tools")+link("lldb-gui-rs (Periscope)"), link("xcp-tools")+link("opensda")+" gdb"]),
 ("Calibrate", ["", "", link("ElfGrinder")+" ELF, A2L, HEX", link("ElfGrinder")+" patch &amp; flash", link("ElfGrinder")+" DCM release"]),
]
rows = "".join(f'<div class="lane">{lane}</div>' + "".join(f'<div class="cell{"" if c else " empty"}">{c}</div>' for c in cells) for lane, cells in grid)
groups_html = "".join(f'<a class="gcard g-{k}" href="{h}"><h3>{n}</h3><p>{d}</p><div class="names">{", ".join(html.escape(t[0]) for t in T if t[2]==k)}</div></a>' for k,n,h,d in GROUPS)

# timeline
tl = sorted([t for t in T if t[4][0].isdigit()], key=lambda t: t[4])
tl_html = "".join(f'<li class="g-{t[2]}"><time>{t[4]}</time><b>{html.escape(t[0])}</b></li>' for t in tl)

page("index.html", "Ecosystem", f'''
<h1>The <span class="brand">eabi</span> e200 ecosystem</h1>
<p class="lede">One toolchain, one ELF, from the Simulink model to the MPC5744P. Every tool below sits somewhere in the model-based design pipeline, and every test level, MIL to HIL, reuses the same build, the same symbols, and the same XCP interface.</p>
<h2>Pipeline map</h2>
<p>Columns are X-in-the-loop levels, rising in fidelity. Rows are what each tool does.</p>
<div class="scroll"><div class="pipe">
<div class="hdr spacer"></div><div class="hdr" style="background:#3b4756">Model</div><div class="hdr" style="background:#2f7d4f">MIL</div><div class="hdr" style="background:#1f5fae">SIL</div><div class="hdr" style="background:#7a4bb0">PIL / XIL</div><div class="hdr" style="background:#b5452f">HIL / Target</div>
{rows}
</div>
</div>
<div class="legend"><span><span class="tool">blue</span> eabi tool</span><span>{X("grey")} third-party it plugs into</span></div>
<h2>The digital thread</h2>
<div class="flow">
<div class="step"><b>1 · Model</b><span>Simulink + DEVKIT blockset</span></div>
<div class="step"><b>2 · Generate</b><span>Embedded Coder C + A2L</span></div>
<div class="step"><b>3 · Compile</b><span>llvm e200 → <code>app.elf</code></span></div>
<div class="step"><b>4 · Execute</b><span>qemu · qemu-sil · dekit-sil · DEVKIT</span></div>
<div class="step"><b>5 · Observe</b><span>xcp-tools · Periscope</span></div>
<div class="step"><b>6 · Calibrate</b><span>ElfGrinder → HEX, S19, DCM</span></div>
<div class="step"><b>7 · Compare</b><span>back-to-back vs. MIL</span></div>
</div>
<p>The same <code>app.elf</code> and A2L feed every level, so a signal measured in QEMU has the same name, address and scaling on the bench.</p>
<h2>Tool groups</h2>
<div class="gcards">{groups_html}</div>
<h2>When e200 work started</h2>
<p>From git history. The 2017–2018 entries are the first round of MPC57xx work; December 2026 is the LLVM-based rebuild, which went from compiler to Simulink target in three weeks.</p>
<ol class="timeline">{tl_html}</ol>
''')

# ---------- group pages ----------
for k, n, h, d in GROUPS:
    cards = "".join(card(t) for t in T if t[2]==k)
    page(h, n.replace("&amp;","&") if False else n, f'<h1>{n}</h1><p class="lede">{d}</p><div class="cards">{cards}</div>')

# ---------- tools list ----------
trs = "".join(f'<tr class="g-{t[2]}"><td><b>{html.escape(t[0])}</b></td><td><a href="{next(g[2] for g in GROUPS if g[0]==t[2])}#{t[1].split("/")[-1]}">{next(g[1] for g in GROUPS if g[0]==t[2])}</a></td><td><code>{t[1]}</code></td><td>{pills(t[3])}</td><td class="nw">{t[4]}</td><td>{t[5]}</td></tr>' for t in sorted(T, key=lambda t:(t[4]=="—", t[4])))
page("tools.html", "All tools", f'''<h1>All tools</h1>
<p class="lede">Every repository in the ecosystem, sorted by when e200 work started in its git history.</p>
<div class="scroll"><table><thead><tr><th>Tool</th><th>Group</th><th>Repo</th><th>Levels</th><th>e200 start</th><th>Origin</th></tr></thead><tbody>{trs}</tbody></table></div>
<h2>How the dates were found</h2>
<ul>
<li>Our own repos: the first commit in <code>git log --all</code>.</li>
<li>Forks of LLVM, QEMU and Trampoline: the first commit by us in the fork, not the upstream root commit. LLVM: first <code>[eabivle]</code> commit. QEMU: the e200 emulator plan. Trampoline: the MPC5744P requirements plan.</li>
<li>ElfGrinder dates to 2017 but became the e200 calibration editor on 2026-12-23.</li>
<li>clang-tidy-misra and simulink_BetterPortOrder are general tools that the pipeline uses, so they have no e200 start.</li>
</ul>''')
print("ok")
