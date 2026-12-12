"""Builds resume.pdf for the main (machine learning) portfolio.

Usage:  python build_resume.py [portfolio-url]
The QR code and the portfolio links point at the URL (default below). Re-run with the
real GitHub Pages address once the repository exists.
"""
import sys, pathlib
import fitz          # PyMuPDF
import segno         # QR code

URL = sys.argv[1] if len(sys.argv) > 1 else 'https://voidsyntax-dev.github.io/portfolio/'
SHOW = URL.replace('https://', '').rstrip('/')
HERE = pathlib.Path(__file__).parent
SRC_PHOTO_PDF = pathlib.Path(__file__).parent / 'resume.pdf'      # the photo is taken from the existing resume
OUT = HERE / 'resume.pdf'
TMP = HERE / '_body.pdf'

PHONE, EMAIL = '+91-8347484899', 'anantmukherjee.che@gmail.com'
LINKEDIN, GITHUB = 'linkedin.com/in/anant-mukherjee-954b27367', 'github.com/voidsyntax-dev'

# ------------------------------------------------------------------ content
def head(left, right, sub_l=None, sub_r=None, lead=''):
    h = '<table class="e"><tr><td class="l"><b>%s</b>%s</td><td class="r"><b>%s</b></td></tr>' % (left, lead, right)
    if sub_l or sub_r:
        h += '<tr><td class="l"><i>%s</i></td><td class="r"><i>%s</i></td></tr>' % (sub_l or '', sub_r or '')
    return h + '</table>'

def proj(title, tools, bullets, brk=False):
    li = ''.join('<li>%s</li>' % b for b in bullets)
    return '<div class="pj%s"><p class="pt"><b>%s</b> | <i>%s</i></p><ul>%s</ul></div>' % (' brk' if brk else '', title, tools, li)

def section(name): return '<h2>%s</h2>' % name

def skill(label, text): return '<p class="sk"><b>%s:</b> %s</p>' % (label, text)

def job(left, right, sub_l, sub_r, text):
    return head(left, right, sub_l, sub_r) + '<ul><li>%s</li></ul>' % text

html = ''
html += section('Summary')
html += ('<p class="just">Chemical engineering undergraduate at NIT Calicut building machine learning for process and plant '
         'operations: soft sensors, MPC-guided reinforcement learning control, plant-wide fault detection, renewable power '
         'forecasting and computer vision for instrument reading. Backed by refinery simulation in DWSIM, Python-built '
         'equipment design tools, and refinery and chemical plant internships at Reliance, IOCL and Jubilant Ingrevia.</p>')

html += section('Experience')
html += job('Reliance Industries Limited, VMD Site', 'Dec 2026', 'Intern, Naphtha Cracker Plant', 'Vadodara, Gujarat',
    'Observed how the mother NCP plant sets the operating objectives for the naphtha cracker complex, with each downstream '
    'olefins unit depending on its feed rate and product quality, and how safety and SOP compliance are kept central to '
    'meeting production targets without compromising plant reliability.')
html += job('Indian Oil Corporation Limited (IOCL), Gujarat Refinery', 'May 2026 &ndash; Jul. 2026', 'Refinery Intern', 'Vadodara, Gujarat',
    'Studied the configuration and operating objectives of the Crude (CDU), Vacuum (VDU), Hydrocracker, Delayed Coker and FCC '
    'units, and mapped the material flows and product routing between them, tracing how primary distillation and secondary '
    'conversion upgrade crude into fuels and linking each stream to the transportation-fuel and product pools.')
html += job('Jubilant Ingrevia', 'Nov. 2025 &ndash; Dec. 2025', 'Production Intern', 'Savli, Gujarat',
    'Analyzed the end-to-end production of aqueous choline chloride in a continuous plant, from raw material handling through '
    'concentration, storage and product dispatch.')

html += section('Projects')
html += proj('Soft Sensor for Ethylbenzene Production', 'Aspen Dynamics, Python, scikit-learn', [
    'Designed a soft sensor that turns live temperature, pressure, flow and level readings into real-time estimates of outlet '
    'ethylbenzene and diethylbenzene compositions, which cannot be measured directly in real time.',
    'Generated dynamic training data in Aspen Dynamics under randomized setpoint and feed changes for a series alkylation where '
    'ethylbenzene reacts further to diethylbenzene and both compete for ethylene; handled strong sample autocorrelation with lag '
    'features and a time-ordered 70/30 split to prevent leakage.',
    'Compared Ridge, PLS, random forest, SVR, gradient boosting and MLP models; the selected MLPs predicted unseen compositions '
    'with R&sup2; of 0.979 for ethylbenzene and 0.892 for trace-level diethylbenzene.',
])
html += proj('Reinforcement Learning Control of a Van de Vusse CSTR', 'PPO, Imitation Learning, MPC', [
    'Modelled a jacketed CSTR from first-principles balances, validated it against literature data, and built a Gymnasium '
    'environment with dead time, analyzer delay, noise, valve limits and drifting disturbances.',
    'Built a dual-PI baseline and an offset-free nonlinear MPC (CasADi + IPOPT), then trained an MPC-guided PPO agent with '
    'behaviour cloning, a decaying imitation loss and DAgger on a Kaggle GPU.',
    'On a held-out plant with 15&ndash;22% kinetic mismatch, the agent matched MPC tracking error (0.046 vs 0.110 mol/L for PI) '
    'at 0.6 ms per decision, 20&ndash;50&times; less compute, with no temperature-limit violations.',
])
html += proj('Heat-Integrated Crude and Vacuum Refinery Flowsheet', 'DWSIM, Python', [
    'Scripted a 100 kbpd crude and vacuum unit in DWSIM, with desalting, light-ends columns, amine treating and Claus sulphur '
    'recovery, and designed an 18-exchanger preheat network recovering 107 MW (90% of the pinch target).',
    'Sized the exchangers with my own shell-and-tube design tool, splitting the crude into two paths to stay within pump '
    'pressure (12,748 m&sup2; in 76 shells).',
    'Heater duty falls from 150 to 45 MW (screening estimate: US$17.7 million a year, 1.3-year payback); my crude assay model '
    'predicts the heater duty on other crudes from four lab tests to within 0.6 MW (median, 180 assays).',
])
html += proj('Which Crudes Need a Full Assay?', 'scikit-learn, Conformal Prediction, Linear Programming', [
    'Predicted crude distillation yields and sulphur from four lab tests (182 assays, 126 crudes) with calibrated error bars, and '
    'judged the model by the purchase decision it leads to, using a refinery linear program.',
    'Picked the best of five unseen crudes 74% of the time against 54% for API gravity alone; testing the least certain 30% in '
    'full removes about 60% of the remaining losses.',
])
html += proj('Tennessee Eastman Fault Detection and Diagnosis', 'PCA, XGBoost, LSTM Autoencoder', bullets=[
    'Built PCA (T&sup2;, SPE), XGBoost and LSTM autoencoder pipelines for 20 faults across 52 process variables on the official '
    'benchmark split, with one fixed alarm rule and thresholds set only on held-out normal runs.',
    'XGBoost detected 98.0% of faulty runs with 86.5% diagnosis accuracy at 0.20% false alarms over 5 seeds; leakage checks '
    'passed, and the compiled Fortran simulator matched its operating point within 0.24%.',
])
html += proj('Day-Ahead Solar and Wind Power Forecasting', 'LightGBM, Quantile Regression, Weather Forecast Data', brk=True, bullets=[
    'Built 1&ndash;24 h ahead forecasts of Belgian solar, onshore and offshore wind from archived ECMWF weather forecasts, using '
    'only inputs available at issue time; LightGBM point and 10/50/90% quantile models on physics features.',
    'Cut nRMSE by 54% for solar and 10&ndash;23% for wind over persistence and power-curve baselines, and beat the grid '
    'operator&rsquo;s day-ahead forecast for onshore (3.94 vs 4.08%) and offshore wind (8.57 vs 8.85%).',
])
html += proj('Shell-and-Tube Heat Exchanger Design Tool', 'Python, Bell&ndash;Delaware, TEMA', [
    'Developed a Python package (command line and browser) with 205 tests that designs exchangers by the Bell&ndash;Delaware '
    'method, and used it to size the refinery preheat train.',
])

html += section('Technical Skills')
html += skill('Languages', 'Python, <span style="white-space:nowrap;font-family:sans-serif;font-size:8.6pt">C++</span>, MATLAB')
html += skill('Machine Learning', 'scikit-learn, XGBoost, LightGBM, PyTorch, Ridge, PLS, SVR, random forest, MLP, LSTM autoencoder, PCA, quantile regression, conformal prediction, feature engineering, time-series validation')
html += skill('Computer Vision', 'YOLO11 pose estimation, OpenCV, homography-based image rectification')
html += skill('Reinforcement Learning &amp; Control', 'PPO, Stable-Baselines3, Gymnasium, behaviour cloning, DAgger, reward shaping, nonlinear MPC (CasADi, IPOPT), PI tuning')
html += skill('Process Analytics', 'Soft sensors, fault detection and diagnosis, statistical process monitoring (T&sup2;, SPE), anomaly detection, energy forecasting')
html += skill('Process Simulation', 'Aspen Plus, Aspen HYSYS, Aspen Dynamics, DWSIM')
html += skill('Data &amp; Tools', 'NumPy, Pandas, SciPy, Matplotlib, Jupyter, pytest, Git / GitHub, Kaggle GPU, Excel')

html += section('Education')
html += head('National Institute of Technology Calicut', 'May 2028', 'B.Tech, Chemical Engineering &mdash; CGPA: 8.78 / 10', 'Kozhikode, Kerala')
html += head('Green Valley High School', '2024', 'CBSE Class XII &mdash; 93.2%', 'Vadodara, Gujarat')
html += head('Bright Day School', '2022', 'CBSE Class X &mdash; 94.8%', 'Vadodara, Gujarat')

html += section('Certifications')
html += '<table class="e"><tr><td class="l">Excel Basics for Data Analysis</td><td class="r"><i>IBM</i></td></tr>'
html += '<tr><td class="l">Introduction to OSHA: Safety Standards and Compliance</td><td class="r"><i>Coursera</i></td></tr></table>'
html += section('Achievements &amp; Recognition')
html += '<table class="e"><tr><td class="l">Top 50 Projects Across India</td><td class="r"><i>Atal Innovation Mission (AIM), 2022</i></td></tr>'
html += '<tr><td class="l">JEE Mains All India Rank 20,972</td><td class="r"><i>2024</i></td></tr>'
html += '<tr><td class="l">JEE Advanced All India Rank 20,466</td><td class="r"><i>2024</i></td></tr></table>'

css = '''
body{margin:0;padding:0;font-family:serif;font-size:9.5pt;line-height:1.18;color:#000}
h2{font-size:11.5pt;font-weight:normal;margin:8pt 0 3pt 0;padding-bottom:1pt;border-bottom:0.6pt solid #000}
p{margin:0}
.just{text-align:justify}
table.e{width:100%;margin:2.5pt 0 0 0;border-collapse:collapse}
td{padding:0;vertical-align:top}
td.l{text-align:left}
td.r{text-align:right}
p.pt{margin:3.5pt 0 0 0}
.pj{page-break-inside:avoid}
.brk{page-break-before:always}
p.sk{margin:1.2pt 0 0 0;text-align:justify}
ul{margin:1.5pt 0 0 0;padding-left:11pt;list-style-type:disc}
li{margin:0 0 0.9pt 0;text-align:justify}
'''

# ------------------------------------------------------------------ body pages
A4 = fitz.paper_rect('a4')
def rectfn(n, filled):
    return A4, (fitz.Rect(36, 128, 559, 808) if n == 0 else fitz.Rect(36, 36, 559, 808)), None

story = fitz.Story(html=html, user_css=css)
writer = fitz.DocumentWriter(str(TMP))
more, n = 1, 0
story.write(writer, rectfn)
writer.close()

# ------------------------------------------------------------------ header on page 1
doc = fitz.open(str(TMP))
pg = doc[0]
F, FB, FI = 'tiro', 'tibo', 'tiit'

# name in small caps
x = 36
for word_i, word in enumerate(['Anant', 'Mukherjee']):
    for k, ch in enumerate(word):
        size = 24 if k == 0 else 19
        t = ch.upper()
        pg.insert_text((x, 52), t, fontname=F, fontsize=size)
        x += fitz.get_text_length(t, fontname=F, fontsize=size) + 0.4
    x += 8

def icon(kind, cx, cy):
    r = 4.2
    sh = pg.new_shape()
    if kind == 'phone':
        sh.draw_rect(fitz.Rect(cx - 2.6, cy - 4.2, cx + 2.6, cy + 4.2), radius=0.25)
        sh.draw_circle((cx, cy + 2.6), 0.55)
    elif kind == 'mail':
        sh.draw_rect(fitz.Rect(cx - 4.3, cy - 3.1, cx + 4.3, cy + 3.1))
        sh.finish(color=(0, 0, 0), fill=None, width=0.8); sh.commit(); sh = pg.new_shape()
        sh.draw_line((cx - 4.3, cy - 3.1), (cx, cy + 0.6)); sh.draw_line((cx, cy + 0.6), (cx + 4.3, cy - 3.1))
    elif kind == 'globe':
        sh.draw_circle((cx, cy), r)
        sh.draw_oval(fitz.Rect(cx - 1.9, cy - r, cx + 1.9, cy + r))
        sh.draw_line((cx - r, cy), (cx + r, cy))
    sh.finish(color=(0, 0, 0), fill=None, width=0.8)
    sh.commit()
    if kind in ('in', 'gh'):
        sh = pg.new_shape()
        if kind == 'in':
            sh.draw_rect(fitz.Rect(cx - 4.2, cy - 4.2, cx + 4.2, cy + 4.2), radius=0.2)
        else:
            sh.draw_circle((cx, cy), 4.4)
        sh.finish(color=(0, 0, 0), fill=(0, 0, 0)); sh.commit()
        label = 'in' if kind == 'in' else 'G'
        w = fitz.get_text_length(label, fontname='hebo', fontsize=6.2)
        pg.insert_text((cx - w / 2, cy + 2.2), label, fontname='hebo', fontsize=6.2, color=(1, 1, 1))

rows = [('phone', PHONE, None), ('mail', EMAIL, 'mailto:' + EMAIL), ('in', LINKEDIN, 'https://www.' + LINKEDIN),
        ('gh', GITHUB, 'https://' + GITHUB), ('globe', SHOW, URL)]
y = 70
for kind, text, link in rows:
    icon(kind, 41, y - 3.2)
    pg.insert_text((52, y), text, fontname=F, fontsize=9.3)
    if link:
        pg.insert_link({'kind': fitz.LINK_URI, 'from': fitz.Rect(52, y - 9, 52 + fitz.get_text_length(text, fontname=F, fontsize=9.3), y + 2.5), 'uri': link})
    y += 12.8

# QR (vector), pointing at the portfolio
qr = segno.make(URL, error='m', boost_error=False)
mat = [list(r) for r in qr.matrix]
N = len(mat)
quiet = 0
size = 82
cell = size / N
qx, qy = 386, 26
pg.draw_rect(fitz.Rect(qx - 2, qy - 2, qx + size + 2, qy + size + 2), color=None, fill=(1, 1, 1))
sh = pg.new_shape()
for r_i, row in enumerate(mat):
    for c_i, v in enumerate(row):
        if v:
            sh.draw_rect(fitz.Rect(qx + c_i * cell, qy + r_i * cell, qx + (c_i + 1) * cell + 0.15, qy + (r_i + 1) * cell + 0.15))
sh.finish(color=None, fill=(0, 0, 0)); sh.commit()
cap = 'Portfolio'
cw = fitz.get_text_length(cap, fontname=FI, fontsize=8.5)
pg.insert_text((qx + size / 2 - cw / 2, qy + size + 11), cap, fontname=FI, fontsize=8.5)
pg.insert_link({'kind': fitz.LINK_URI, 'from': fitz.Rect(qx, qy, qx + size, qy + size + 14), 'uri': URL})

# photo from the existing resume
src = fitz.open(stream=SRC_PHOTO_PDF.read_bytes(), filetype='pdf')
img = max(src[0].get_images(full=True), key=lambda i: i[2] * i[3] if i[5] != 'DeviceGray' else 0)
data = src.extract_image(img[0])['image']
px, py, pw, ph = 490, 24, 69, 89
pg.insert_image(fitz.Rect(px, py, px + pw, py + ph), stream=data, keep_proportion=False)
pg.draw_rect(fitz.Rect(px, py, px + pw, py + ph), color=(0.55, 0.55, 0.55), width=0.6)

# ---- project titles link to their repositories
_GH = 'https://github.com/voidsyntax-dev'
_CHEME = _GH + '/Chemical-Engineering-Projects/tree/main/'
LINKS = {
    'Soft Sensor for Ethylbenzene Production': _CHEME + 'Soft%20Sensor%20for%20Ethylbenzene%20Production',
    'Tennessee Eastman Fault Detection and Diagnosis': _GH + '/Tennessee-Eastman',
    'Which Crudes Need a Full Assay?': _CHEME + 'Crude%20Assay%20Predictor',
    'Heat-Integrated Crude and Vacuum Refinery Flowsheet': _CHEME + 'Crude%20and%20Vacuum%20Refinery%20Flowsheet%20with%20Heat%20Integration%20(DWSIM)',
    'Shell-and-Tube Heat Exchanger Design Tool': _CHEME + 'Shell%20and%20Tube%20heat%20exchanger%20design',
    'Reinforcement Learning Control of a Van de Vusse CSTR': _GH + '/RL-Valve',
    'Day-Ahead Solar and Wind Power Forecasting': _GH + '/Clean-energy-prediction',
}
for _title, _url in LINKS.items():
    _found = 0
    for _pg in doc:
        for _r in _pg.search_for(_title) or _pg.search_for(_title.replace("fi", "\ufb01")):   # the PDF may store fi as one ligature character
            if _r.x0 < 60:                     # only the project heading, which starts at the left margin
                _pg.insert_link({'kind': fitz.LINK_URI, 'from': fitz.Rect(_r.x0, _r.y0 + 2.5, _r.x1, _r.y1 - 3), 'uri': _url}); _found += 1
    assert _found == 1, (_title, _found)

doc.set_metadata({'title': 'Anant Mukherjee - Resume', 'author': 'Anant Mukherjee'})
doc.save(str(OUT), garbage=3, deflate=True)
print('pages:', doc.page_count, 'url:', URL)
doc.close(); src.close()
try:
    TMP.unlink()
except OSError:
    pass
