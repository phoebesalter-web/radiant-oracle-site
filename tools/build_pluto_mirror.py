"""Builds pluto-mirror/index.html (experimental prototype, kept apart from the 64 PSYKEYS journeys).
Run:  python3 tools/build_pluto_mirror.py ."""
import html, os, sys
e = html.escape
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."

STATEMENTS = [
    "I say yes before I've checked whether I actually want to.",
    "I can feel responsible for keeping everyone happy.",
    "I feel guilty when I put my own needs first.",
    "I sometimes hide what I really think to keep the peace.",
    "I want to be truly seen, but letting people see the real me can feel vulnerable.",
]
CHOICES = ["Yes", "Sometimes", "No", "Not Sure"]

# (label, the question exactly as agreed, a gentle line of guidance)
STAGES = [
    ("1 · Recognition", ["What am I experiencing?"],
     "Start with whatever is here, as it is. A thought, a feeling or simply “not sure” all count."),
    ("2 · Enter the Body", ["What happens inside me?", "Where do I notice it?"],
     "You might sense warmth, tightness, a flutter, heaviness, stillness or nothing at all. Nothing is a fine answer."),
    ("3 · Witness", ["What is here?", "What happens when I acknowledge it?"],
     "There is nothing to fix. Let it be noticed, the way you might sit beside a friend."),
    ("4 · Movement", ["Does anything change, or remain as it is?"],
     "Both are fine. Sometimes something shifts and sometimes it stays exactly as it is. Neither means you are doing it wrong."),
    ("5 · Inquiry", ["What might I be protecting?", "What do I imagine could happen if I responded differently?"],
     "Stay with a small, present-day situation rather than a difficult memory. There is no need to go anywhere that feels like too much."),
    ("6 · Message", ["Is there anything I want to acknowledge or understand?"],
     "Perhaps there is, perhaps not. You don’t need a message."),
    ("7 · Integration", ["Is there a positively stated belief I genuinely want to explore?"],
     "Only if one feels true enough to try. For example: “My needs matter too” or “I can be myself and still belong.” These are examples, not instructions."),
    ("8 · Embodied Integration", ["What happens when I say that statement?"],
     "Say it silently or aloud, if you like, and notice how your body responds. It may feel unfamiliar, flat or true. All of that is simply information."),
    ("9 · Completion", ["Is this complete for now?"],
     "You can stop here, or return another day. Complete for now is enough."),
]

GROUND = ["Take one more gentle breath.", "Feel your feet on the ground and notice how your body feels now."]
PAUSE = "Pause here. There is nothing to do. Breathe, look around the room, and come back whenever you like, or simply leave. Nothing is lost."

def tools(stage_id, completable=True):
    complete = '\n        <button type="button" class="pm-tool" data-act="complete">Complete for now</button>' if completable else ''
    return f'''      <div class="pm-tools" hidden>
        <button type="button" class="pm-tool" data-act="pause" aria-expanded="false">Pause</button>
        <button type="button" class="pm-tool" data-act="ground" aria-expanded="false">Ground</button>{complete}
      </div>
      <div class="pm-panel" role="region" aria-label="Pause or ground" tabindex="-1" hidden></div>'''

def controls(next_id, label):
    return f'''      <div class="storm-controls" data-reveals="{next_id}" hidden>
        <button type="button" class="rx-btn" aria-controls="{next_id}" aria-expanded="false">{label}</button>
      </div>'''

def statement_block(i, s):
    opts = "\n".join(
        f'''          <label class="pm-choice"><input type="radio" name="s{i}" value="{e(c)}"><span>{e(c)}</span></label>''' for c in CHOICES)
    return f'''      <fieldset class="pm-statement">
        <legend>{e(s)}</legend>
        <div class="pm-choices">
{opts}
        </div>
      </fieldset>'''

stage_html = []
for n, (label, qs, guide) in enumerate(STAGES, start=1):
    sid = f"pm-{n}"
    nxt = f"pm-{n+1}" if n < len(STAGES) else "pm-share"
    btn = "Continue" if n < len(STAGES) else "Continue to the ending"
    qhtml = "<br>".join(e(q) for q in qs)
    last = n == len(STAGES)
    stage_html.append(f'''    <div class="step" id="{sid}" data-pm-stage>
      <p class="label" tabindex="-1">{e(label)}</p>
      <p class="questions">{qhtml}</p>
      <p class="pm-guide">{e(guide)}</p>
{controls(nxt, btn)}
{tools(sid, completable=not last)}
    </div>''')

statements = "\n".join(statement_block(i, s) for i, s in enumerate(STATEMENTS, start=1))
STAGES_HTML = "\n\n".join(stage_html)

PAGE = f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Pluto Mirror · Libra Prototype · Phoebe Affirmations (private prototype)</title>
<meta name="description" content="A private prototype: a gentle self-guided reflection for people exploring Pluto in Libra.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Lato:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../style.css">
<link rel="stylesheet" href="../reveal.css">
<style>
  /* Pluto Mirror prototype: only what the shared styles don't already cover */
  .storm-tag {{ text-align: center; font-size: 12px; letter-spacing: .14em; text-transform: uppercase; color: var(--soft); margin: 0 0 22px; }}
  .storm-demo {{ font-size: 15px; color: var(--soft); border-left: 3px solid var(--gold-soft); padding-left: 14px; margin: 0 0 22px; }}
  .storm-demo strong {{ color: var(--ink); font-weight: 700; }}
  .storm-care {{ background: color-mix(in srgb, var(--gold-soft) 14%, var(--paper)); border: 1px solid var(--gold-soft); border-radius: 14px; padding: 16px 18px; margin: 22px 0 0; }}
  .storm-care p {{ margin: 0 0 10px; font-size: 15px; }}
  .storm-care p:last-child {{ margin-bottom: 0; }}
  .storm-controls {{ display: flex; flex-direction: column; align-items: center; gap: 8px; margin: 26px 0 4px; }}
  .storm-controls[hidden] {{ display: none; }}
  .pm-guide {{ font-size: 15px; color: var(--soft); margin: 4px 0 0; }}
  .pm-tools {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 4px 6px; margin-top: 14px; }}
  .pm-tools[hidden], .pm-panel[hidden], .pm-share-actions[hidden] {{ display: none; }}
  .pm-tool, .pm-share-btn {{ font: inherit; font-size: 15px; min-height: 44px; padding: 8px 14px; background: none; border: 0; color: var(--ink); text-decoration: underline; text-underline-offset: 4px; cursor: pointer; }}
  .pm-tool[aria-expanded="true"] {{ font-weight: 700; }}
  .pm-tool:focus-visible, .pm-share-btn:focus-visible, .pm-choice input:focus-visible + span, .pm-close:focus-visible {{ outline: 3px solid var(--gold-text); outline-offset: 3px; }}
  .pm-panel {{ margin-top: 10px; padding: 14px 16px; border: 1px solid var(--gold-soft); border-radius: 14px; background: color-mix(in srgb, var(--gold-soft) 14%, var(--paper)); font-size: 15px; }}
  .pm-panel:focus {{ outline: none; }}
  .pm-panel p {{ margin: 0 0 8px; }}
  .pm-close {{ font: inherit; font-size: 15px; min-height: 44px; padding: 8px 14px; background: none; border: 0; color: var(--ink); text-decoration: underline; text-underline-offset: 4px; cursor: pointer; }}
  fieldset.pm-statement {{ border: 0; padding: 0; margin: 0 0 22px; min-width: 0; }}
  .pm-statement legend {{ padding: 0; margin-bottom: 10px; font-family: "Cormorant Garamond", Georgia, serif; font-style: italic; font-size: 22px; line-height: 1.35; }}
  .pm-choices {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }}
  @media (min-width: 560px) {{ .pm-choices {{ grid-template-columns: repeat(4, 1fr); }} }}
  .pm-choice {{ position: relative; display: block; }}
  .pm-choice input {{ position: absolute; opacity: 0; inset: 0; width: 100%; height: 100%; margin: 0; cursor: pointer; }}
  .pm-choice span {{ display: flex; align-items: center; justify-content: center; min-height: 48px; padding: 8px 10px; text-align: center; font-size: 16px; border: 1px solid var(--gold-soft); border-radius: 999px; background: var(--paper); color: var(--ink); }}
  .pm-choice input:checked + span {{ background: color-mix(in srgb, var(--gold-soft) 40%, var(--paper)); border: 2px solid var(--gold); font-weight: 700; }}
  .pm-aloud {{ font-size: 15px; color: var(--soft); }}
  .pm-link {{ margin: 12px 0 0; font-size: 14px; word-break: break-all; color: var(--soft); }}
  .pm-status {{ min-height: 1.5em; font-size: 15px; margin: 8px 0 0; }}
  .storm-leave {{ text-align: center; margin: 22px 0 0; font-size: 15px; }}
  .storm-leave a {{ color: var(--ink); text-underline-offset: 4px; }}
</style>
</head>
<body>
<main>

  <header class="brand">
    <div class="star">✦</div>
    <p class="name">Phoebe</p>
    <div class="tag">Affirmations</div>
  </header>

  <p class="storm-tag">Pluto Mirror — Libra Prototype · private</p>

  <section class="journey rx" id="journey" aria-label="Pluto Mirror, Libra prototype">

    <div class="step" id="pm-intro">
      <p class="label">Pluto Mirror — Libra Prototype</p>
      <p class="storm-demo"><strong>For people exploring Pluto in Libra.</strong><br>It is for people who already know their Pluto sign. It doesn't calculate or confirm anyone's placement.</p>
      <p>Pluto in Libra can be explored as a symbolic lens for connection, belonging, reciprocity, autonomy and the ways we sometimes adapt in relationships.</p>
      <p>These are possibilities, not predictions. They aren't true for everyone, and nothing here is inevitable. Take what resonates and leave the rest.</p>
      <p>The central idea is presence, not fixing. Nothing needs to change, and you don't need to feel anything in particular.</p>
      <div class="storm-care" role="note" aria-label="Before you begin">
        <p>This is a space for gentle reflection. It is not therapy or psychological treatment, and it doesn't diagnose anything or promise healing.</p>
        <p>There is no right way to feel. You can pause, ground, skip or complete for now at any time. You don't need to write anything, and nothing you choose or think here is saved or sent anywhere.</p>
      </div>
{controls("pm-statements", "Begin gently")}
{tools("pm-intro", completable=False)}
    </div>

    <div class="step" id="pm-statements" data-pm-stage>
      <p class="label" tabindex="-1">Statements to try on</p>
      <p class="pm-aloud">Notice how each one lands. You might read them aloud, if you wish. Answer as many or as few as you like, or none at all.</p>
{statements}
{controls("pm-1", "Continue")}
{tools("pm-statements")}
    </div>

{STAGES_HTML}

    <div class="step" id="pm-share" data-pm-stage>
      <p class="label" tabindex="-1">Find Your Mirror</p>
      <p>Know someone who also has Pluto in Libra? Invite them to explore their own mirror. You might recognise similar patterns—or discover how differently you've experienced them.</p>
      <div class="pm-share-actions" hidden>
        <button type="button" class="rx-btn" id="pm-share-btn">Share</button>
        <button type="button" class="pm-share-btn" id="pm-copy-btn">Copy link</button>
      </div>
      <p class="pm-link" id="pm-link"></p>
      <p class="pm-status" id="pm-status" role="status" aria-live="polite"></p>
      <p class="storm-leave"><a href="../">Leave quietly</a></p>
    </div>

  </section>

  <footer>A kinder you · A brighter tomorrow</footer>

</main>
<script>
  /* Pluto Mirror prototype. Everything stays on this page: nothing is typed, saved, tracked or sent. */
  (function () {{
    var journey = document.getElementById('journey');
    var stages = Array.prototype.slice.call(journey.querySelectorAll('[data-pm-stage]'));
    var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var GROUND = {GROUND!r};
    var PAUSE = {PAUSE!r};

    stages.forEach(function (s) {{ s.hidden = true; }});
    journey.querySelectorAll('.storm-controls, .pm-tools').forEach(function (c) {{ c.hidden = true; }});
    journey.querySelectorAll('.pm-share-actions').forEach(function (c) {{ c.hidden = false; }});
    var intro = document.getElementById('pm-intro');
    intro.querySelector('.storm-controls').hidden = false;
    intro.querySelector('.pm-tools').hidden = false;

    function bringIntoView(el) {{
      var vh = (window.visualViewport && window.visualViewport.height) || window.innerHeight;
      var gap = Math.max(80, Math.round(vh * 0.16));
      var top = el.getBoundingClientRect().top + window.pageYOffset - gap;
      window.scrollTo({{ top: Math.max(0, top), behavior: calm ? 'auto' : 'smooth' }});
    }}

    function closePanels() {{
      journey.querySelectorAll('.pm-panel').forEach(function (p) {{ p.hidden = true; p.innerHTML = ''; }});
      journey.querySelectorAll('.pm-tool[aria-expanded]').forEach(function (b) {{ b.setAttribute('aria-expanded', 'false'); }});
    }}

    function show(id) {{
      var stage = document.getElementById(id);
      closePanels();
      stage.hidden = false;
      stage.classList.add('rx-in');
      var c = stage.querySelector('.storm-controls'); if (c) c.hidden = false;
      var t = stage.querySelector('.pm-tools'); if (t) t.hidden = false;
      var label = stage.querySelector('.label');
      if (label) label.focus({{ preventScroll: true }});
      bringIntoView(stage);
    }}

    // Primary "Continue" buttons: reveal the next stage and retire this stage's buttons
    journey.querySelectorAll('.storm-controls').forEach(function (c) {{
      var btn = c.querySelector('.rx-btn');
      btn.addEventListener('click', function () {{
        btn.setAttribute('aria-expanded', 'true');
        c.hidden = true;
        c.parentNode.querySelectorAll('.pm-tools').forEach(function (t) {{ t.hidden = true; }});
        show(c.getAttribute('data-reveals'));
      }});
    }});

    // Complete for now: go to the ending. Everything already read stays on the page.
    function complete() {{
      show('pm-9');
      journey.querySelectorAll('.storm-controls, .pm-tools').forEach(function (c) {{ c.hidden = true; }});
      var share = document.getElementById('pm-share');
      share.hidden = false;
      share.classList.add('rx-in');
    }}

    // Pause / Ground / Complete for now
    journey.querySelectorAll('.pm-tools').forEach(function (tools) {{
      var panel = tools.parentNode.querySelector('.pm-panel');
      tools.querySelectorAll('.pm-tool').forEach(function (b) {{
        b.addEventListener('click', function () {{
          var act = b.getAttribute('data-act');
          if (act === 'complete') {{ complete(); return; }}
          var wasOpen = b.getAttribute('aria-expanded') === 'true';
          closePanels();
          if (wasOpen) return;
          b.setAttribute('aria-expanded', 'true');
          panel.innerHTML = '';
          var lines = act === 'pause' ? [PAUSE] : GROUND;
          lines.forEach(function (t) {{ var p = document.createElement('p'); p.textContent = t; panel.appendChild(p); }});
          var close = document.createElement('button'); close.type = 'button'; close.className = 'pm-close';
          close.textContent = act === 'pause' ? 'Resume' : 'Close';
          close.addEventListener('click', function () {{ closePanels(); b.focus(); }});
          panel.appendChild(close);
          panel.hidden = false;
          panel.focus();
        }});
      }});
    }});

    // Find Your Mirror: simple share or copy link
    var link = location.href.split('#')[0];
    document.getElementById('pm-link').textContent = link;
    var status = document.getElementById('pm-status');
    function copy() {{
      function done(ok) {{ status.textContent = ok ? 'Link copied.' : 'Press and hold the link above to copy it.'; }}
      try {{
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(link).then(function () {{ done(true); }}, function () {{ done(false); }});
        else done(false);
      }} catch (e) {{ done(false); }}
    }}
    document.getElementById('pm-copy-btn').addEventListener('click', copy);
    document.getElementById('pm-share-btn').addEventListener('click', function () {{
      if (navigator.share) {{
        navigator.share({{ title: 'Pluto Mirror', text: 'Know someone who also has Pluto in Libra? Explore your own mirror.', url: link }}).catch(function () {{}});
      }} else {{ copy(); }}
    }});
  }})();
</script>
</body>
</html>
'''
os.makedirs(os.path.join(ROOT, "pluto-mirror"), exist_ok=True)
with open(os.path.join(ROOT, "pluto-mirror", "index.html"), "w") as f:
    f.write(PAGE)
print("wrote pluto-mirror/index.html")
