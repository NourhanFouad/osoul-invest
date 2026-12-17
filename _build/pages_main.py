# -*- coding: utf-8 -*-
"""Home, investment models, projects index and project pages."""
from config import page, img, kicker, stat_strip, BASE
from data_projects import PROJECTS, by_slug
from data_invest import STATS, MODELS, COMPARE, RETURNS, PRINCIPLES, PROCESS


def model_cards():
    out = []
    for m in MODELS:
        rows = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in m["rows"][:3])
        out.append(f"""<a class="model" href="invest/#{m['slug']}">
  <span class="mnum">{m['num']}</span>
  <h3>{m['name']}</h3>
  <p>{m['short']}</p>
  <dl class="mini">{rows}</dl>
  <span class="more">التفاصيل</span>
</a>""")
    return '<div class="models">' + "".join(out) + "</div>"


def project_row(p, depth, flip=False):
    r = "../" * depth
    facts = [("النوع", p["kind"]), ("الموقع", p["location"]), ("التسليم", p["delivery"]), ("الحد الأدنى", p["min_invest"])]
    dl = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)
    return f"""<article class="prow{' flip' if flip else ''}">
  <a class="pmedia" href="{r}projects/{p['slug']}/" aria-label="{p['name']}">
    {img(p['img'], p['alt'], '(max-width:760px) 100vw, 46vw', depth, 1200, 800, 'pimg')}
    <span class="pstatus">{p['status']}</span>
  </a>
  <div class="ptext">
    <h3><a href="{r}projects/{p['slug']}/">{p['name']}</a></h3>
    <p>{p['lead']}</p>
    <dl class="spec">{dl}</dl>
    <a class="tlink" href="{r}projects/{p['slug']}/">ملف المشروع كامل</a>
  </div>
</article>"""


def home():
    hero_facts = [("4.2 مليار", "أصول تحت الإدارة"), ("12", "مشروعًا"), ("96%", "التزام بالتسليم")]
    hf = "".join(f'<div><b>{v}</b><span>{l}</span></div>' for v, l in hero_facts)
    steps = "".join(f'<li><span class="sn">{n}</span><b>{t}</b><em>{d}</em></li>' for n, t, d, _, _ in PROCESS)
    pr = "".join(f'<div class="pr"><h3>{t}</h3><p>{d}</p></div>' for t, d in PRINCIPLES)
    rows = "".join(f'<tr><th scope="row">{a}</th><td data-label="المبلغ">{b}</td><td data-label="المدة">{c}</td>'
                   f'<td data-label="العائد المستهدف">{d}</td><td data-label="الناتج التقديري">{e}</td></tr>' for a, b, c, d, e in RETURNS)
    body = f"""
<section class="hero">
  <div class="wrap hgrid">
    <div class="htext">
      {kicker("أصول", "استثمار عقاري · القاهرة")}
      <h1>نستثمر في عقار له طلب حقيقي، بهيكل واضح وموعد خروج.</h1>
      <p class="lead">أصول شركة استثمار عقاري تعمل في غرب القاهرة والعاصمة الإدارية. نختار الأرض والمشروع، نُدير التنفيذ، ونُخرج المستثمر في موعد معلن من البداية: صناديق تطوير، استثمار مباشر بالوحدات، ومحافظ إيجارية مُدارة.</p>
      <div class="hact">
        <a class="btn btn-solid" href="contact/">اطلب مكالمة تعريفية</a>
        <a class="btn btn-line" href="invest/">نماذج الاستثمار</a>
      </div>
      <p class="hnote">المكالمة 20 دقيقة، بلا رسوم. ملف المشروع كامل قبل أي توقيع.</p>
    </div>
    <div class="hmedia">
      {img('hero-compound', 'مبانٍ سكنية منخفضة الارتفاع حول ساحة خضراء في كمبوند', '(max-width:760px) 100vw, 46vw', 0, 1600, 900, 'himg', lazy=False)}
      <div class="hcard">
        {hf}
      </div>
      <p class="hcap">أرقام توضيحية · مشروع رُبى، الشيخ زايد</p>
    </div>
  </div>
</section>

{stat_strip(STATS)}

<section class="band">
  <div class="wrap">
    <div class="shead">
      {kicker("01", "ما نفعله")}
      <h2>ثلاثة نماذج، ولكل نموذج أفق ومخاطر مختلفة</h2>
      <p>لا نبيع نموذجًا واحدًا للجميع. الجلسة الأولى تحدد أي نموذج يناسب سيولتك وأفقك، وأيها لا يناسبك.</p>
    </div>
    {model_cards()}
  </div>
</section>

<section class="band tint">
  <div class="wrap">
    <div class="shead">
      {kicker("02", "المشاريع الحالية")}
      <h2>ثلاثة مشروعات في ثلاث فئات</h2>
      <p>كل مشروع في شركة مستقلة وحساب بنكي مستقل، بجدول زمني معلن ونسبة تنفيذ محدَّثة كل ربع سنة.</p>
    </div>
    {project_row(PROJECTS[0], 0)}
    {project_row(PROJECTS[1], 0, flip=True)}
    {project_row(PROJECTS[2], 0)}
    <p class="smore"><a class="tlink" href="projects/">كل المشاريع ومقارنتها</a></p>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="shead">
      {kicker("03", "معايير القرار")}
      <h2>كيف نحكم على مشروع قبل أن ندخل فيه</h2>
      <p>أربعة معايير نطبّقها على كل مشروع، ونكتب نتيجة كل واحد منها في ملف المشروع.</p>
    </div>
    <div class="principles">{pr}</div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="shead">
      {kicker("04", "كيف نعمل")}
      <h2>خمس خطوات من المكالمة الأولى إلى التقرير الختامي</h2>
    </div>
    <ol class="steps">{steps}</ol>
    <p class="smore"><a class="tlink" href="process/">تفاصيل كل خطوة والمستندات المطلوبة</a></p>
  </div>
</section>

<section class="band tint">
  <div class="wrap narrow">
    <div class="shead">
      {kicker("05", "الأرقام")}
      <h2>أرقام توضيحية لثلاثة استثمارات بمبالغ مختلفة</h2>
      <p>الجدول يوضح شكل الحساب فقط. الأرقام أمثلة وليست عرضًا ولا وعدًا بعائد.</p>
    </div>
    <div class="tablewrap">
      <table class="spec-table stack">
        <thead><tr><th scope="col">النموذج</th><th scope="col">المبلغ</th><th scope="col">المدة</th><th scope="col">العائد المستهدف</th><th scope="col">الناتج التقديري</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <p class="disclaim">العائد المستهدف تقدير يعتمد على سعر الخروج أو الإشغال الفعلي. قد يكون أقل أو أعلى، وقد يكون سالبًا. راجع صفحة <a href="invest/">نماذج الاستثمار</a> لبيان المخاطر.</p>
  </div>
</section>

<section class="ctaband">
  <div class="wrap cgrid">
    <div>
      <h2>مكالمة 20 دقيقة، وملخص مكتوب بعدها</h2>
      <p>نراجع أهدافك وأفقك الزمني، ونقول لك بصراحة إن كان أحد النماذج مناسبًا. لو لم يكن، نقول ذلك في المكالمة نفسها.</p>
    </div>
    <div class="cact">
      <a class="btn btn-solid" href="contact/">اطلب مكالمة</a>
      <a class="btn btn-line" href="about/">عن الشركة</a>
    </div>
  </div>
</section>
"""
    return page("", "أصول للاستثمار العقاري — صناديق تطوير واستثمار مباشر ومحافظ إيجارية",
                "شركة استثمار عقاري في القاهرة: صناديق تطوير المشاريع، الاستثمار المباشر بالوحدات، ومحافظ إيجارية مُدارة. ثلاثة مشروعات في الشيخ زايد والمعادي والعاصمة الإدارية.",
                0, body)


def invest():
    cards = []
    for m in MODELS:
        rows = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in m["rows"])
        paras = "".join(f"<p>{p}</p>" for p in m["body"])
        cards.append(f"""<article class="model-block" id="{m['slug']}">
  <div class="mb-head">
    <span class="mnum">{m['num']}</span>
    <div><h3>{m['name']}</h3><span class="mkind" lang="en">{m['en']}</span></div>
  </div>
  <div class="mb-body">
    <div class="mb-text">{paras}<p class="fit"><b>يناسب:</b> {m['fit']}</p></div>
    <dl class="spec big">{rows}</dl>
  </div>
</article>""")
    crows = "".join(f'<tr><th scope="row">{a}</th><td data-label="صندوق تطوير">{b}</td><td data-label="استثمار مباشر">{c}</td>'
                    f'<td data-label="محفظة إيجارية">{d}</td></tr>' for a, b, c, d in COMPARE)
    rrows = "".join(f'<tr><th scope="row">{a}</th><td data-label="المبلغ">{b}</td><td data-label="المدة">{c}</td>'
                    f'<td data-label="العائد المستهدف">{d}</td><td data-label="الناتج التقديري">{e}</td></tr>' for a, b, c, d, e in RETURNS)
    body = f"""
<section class="pagehead">
  <div class="wrap">
    {kicker("02", "نماذج الاستثمار")}
    <h1>ثلاثة نماذج استثمار، بأرقام معلنة قبل التعاقد</h1>
    <p class="lead">لكل نموذج حد أدنى وأفق زمني وطريقة توزيع مختلفة. هذه الصفحة تشرح الثلاثة كما هي، بما في ذلك ما لا يضمنه أي منها.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">{''.join(cards)}</div>
</section>

<section class="band tint">
  <div class="wrap">
    <div class="shead">{kicker("03", "مقارنة")}<h2>النماذج الثلاثة جنبًا إلى جنب</h2></div>
    <div class="tablewrap">
      <table class="spec-table stack">
        <thead><tr><th scope="col">المعيار</th><th scope="col">صندوق تطوير</th><th scope="col">استثمار مباشر</th><th scope="col">محفظة إيجارية</th></tr></thead>
        <tbody>{crows}</tbody>
      </table>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap narrow">
    <div class="shead">{kicker("04", "مثال حسابي")}<h2>كيف تُحسب النتيجة</h2>
      <p>ثلاثة أمثلة بمبالغ مختلفة، بنفس طريقة الحساب التي نستخدمها في ملف المشروع.</p></div>
    <div class="tablewrap">
      <table class="spec-table stack">
        <thead><tr><th scope="col">النموذج</th><th scope="col">المبلغ</th><th scope="col">المدة</th><th scope="col">العائد المستهدف</th><th scope="col">الناتج التقديري</th></tr></thead>
        <tbody>{rrows}</tbody>
      </table>
    </div>
    <div class="note-box">
      <h3>المخاطر كما هي</h3>
      <ul>
        <li>لا يوجد عائد مضمون. العائد المستهدف يعتمد على سعر الخروج أو الإشغال، وقد يكون سالبًا.</li>
        <li>الصندوق غير سائل قبل نهاية المدة؛ الخروج المبكر يحتاج مشتريًا للحصة وموافقة مدير الصندوق.</li>
        <li>تأخر التسليم يؤثر على توقيت التوزيع، ولو كان العقد ينص على غرامة تأخير.</li>
        <li>تقلبات أسعار مواد البناء وأسعار الفائدة تؤثر على تكلفة التنفيذ، وتُعالج في الجدوى قبل التعاقد.</li>
        <li>الاستثمار العقاري ليس ودائع، ولا يخضع لضمان الودائع المصرفية.</li>
      </ul>
    </div>
    <p class="disclaim">كل الأرقام في هذه الصفحة أمثلة توضيحية لشركة افتراضية، وليست عرضًا استثماريًا.</p>
  </div>
</section>

<section class="ctaband"><div class="wrap cgrid">
  <div><h2>نراجع معك أي نموذج يناسب أفقك</h2><p>مكالمة تعريفية 20 دقيقة، ثم ملخص مكتوب بترشيح واضح أو بعدم الملاءمة.</p></div>
  <div class="cact"><a class="btn btn-solid" href="../contact/">اطلب مكالمة</a><a class="btn btn-line" href="../projects/">المشاريع</a></div>
</div></section>
"""
    return page("invest/", "نماذج الاستثمار — أصول للاستثمار العقاري",
                "صناديق تطوير المشاريع، الاستثمار المباشر بالوحدات، والمحافظ الإيجارية المُدارة: الحد الأدنى والأفق الزمني وطريقة التوزيع والرسوم والمخاطر.",
                1, body, trail=[("نماذج الاستثمار", None)], og_img="assets/img/aerial-city-1600.jpg")


def projects_index():
    rows = "".join(
        f'<tr><th scope="row"><a href="{p["slug"]}/">{p["name"]}</a></th><td data-label="النوع">{p["kind"]}</td>'
        f'<td data-label="الموقع">{p["location"]}</td><td data-label="الوحدات">{p["units"]}</td>'
        f'<td data-label="التسليم">{p["delivery"]}</td><td data-label="الحد الأدنى">{p["min_invest"]}</td>'
        f'<td data-label="الحالة"><span class="pill">{p["status"]}</span></td></tr>'
        for p in PROJECTS)
    cards = "".join(project_row(p, 1, flip=(i % 2 == 1)) for i, p in enumerate(PROJECTS))
    body = f"""
<section class="pagehead">
  <div class="wrap">
    {kicker("03", "المشاريع")}
    <h1>ثلاثة مشروعات، وثلاثة مستويات من الأفق الزمني</h1>
    <p class="lead">مشروع قرب التسليم، ومشروع تحت الإنشاء، ومشروع في بداية الأعمال. الفرق في الأفق هو الفرق في المخاطر والسعر.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="tablewrap">
      <table class="spec-table wide stack">
        <thead><tr><th scope="col">المشروع</th><th scope="col">النوع</th><th scope="col">الموقع</th><th scope="col">الوحدات</th><th scope="col">التسليم</th><th scope="col">الحد الأدنى</th><th scope="col">الحالة</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <p class="disclaim">الأسماء والأسعار ومواعيد التسليم أمثلة توضيحية. نسبة التنفيذ تُحدَّث كل ربع سنة في ملف كل مشروع.</p>
  </div>
</section>

<section class="band tint"><div class="wrap">{cards}</div></section>

<section class="ctaband"><div class="wrap cgrid">
  <div><h2>ملف المشروع كامل قبل أي قرار</h2><p>الجدوى المختصرة، هيكل التكلفة، العقد، وبيانات المطور والمقاول.</p></div>
  <div class="cact"><a class="btn btn-solid" href="../contact/">اطلب ملف مشروع</a></div>
</div></section>
"""
    return page("projects/", "المشاريع — أصول للاستثمار العقاري",
                "ثلاثة مشروعات: كمبوند رُبى في الشيخ زايد، أبراج مِرساة في المعادي، ومجمع مُربَّع الإداري في العاصمة الإدارية.",
                1, body, trail=[("المشاريع", None)], og_img="assets/img/aerial-villas-1600.jpg")


def project(p):
    facts = [("النوع", p["kind"]), ("الموقع", p["location"]), ("مساحة الأرض", p["land"]), ("عدد الوحدات", p["units"]),
             ("التسليم", p["delivery"]), ("الحد الأدنى للاستثمار", p["min_invest"])]
    fgrid = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)
    ut = "".join(f'<tr><th scope="row">{a}</th><td data-label="المساحة">{b}</td><td data-label="الغرف">{c}</td>'
                 f'<td data-label="السعر يبدأ من">{d}</td><td data-label="المتاح">{e}</td></tr>' for a, b, c, d, e in p["unit_types"])
    plan = "".join(f'<div class="pl"><span>{k}</span><b>{v}</b></div>' for k, v in p["plan"])
    amen = "".join(f"<li>{a}</li>" for a in p["amenities"])
    why = "".join(f'<div class="pr"><h3>{t}</h3><p>{d}</p></div>' for t, d in p["why"])
    paras = "".join(f"<p>{x}</p>" for x in p["body"])
    body = f"""
<section class="phero">
  {img(p['img'], p['alt'], '100vw', 2, 1200, 800, 'phero-img', lazy=False, w2=700)}
  <div class="wrap phero-in">
    <p class="kicker light"><span class="kn">{p['kind']}</span><span>{p['location']}</span></p>
    <h1>{p['name']}</h1>
    <p class="lead">{p['lead']}</p>
  </div>
</section>

<section class="band tight">
  <div class="wrap">
    <dl class="facts">{fgrid}</dl>
    <div class="progress">
      <div class="pg-head"><span>نسبة التنفيذ</span><b>{p['progress']}%</b></div>
      <div class="pg-bar" role="img" aria-label="نسبة التنفيذ {p['progress']} بالمئة"><span style="width:{p['progress']}%"></span></div>
      <p class="pg-note">آخر تحديث: نوفمبر 2026 · الحالة: {p['status']}</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap two">
    <div>
      {kicker("01", "عن المشروع")}
      <h2>{p['name']}</h2>
      <div class="prose">{paras}</div>
    </div>
    <figure class="side">
      {img(p['img2'], p['alt2'], '(max-width:760px) 100vw, 40vw', 2, 900, 1200, 'tall')}
      <figcaption>صورة توضيحية للمشروع</figcaption>
    </figure>
  </div>
</section>

<section class="band tint">
  <div class="wrap">
    <div class="shead">{kicker("02", "الوحدات")}<h2>الوحدات المتاحة في المرحلة الحالية</h2></div>
    <div class="tablewrap">
      <table class="spec-table stack">
        <thead><tr><th scope="col">نوع الوحدة</th><th scope="col">المساحة</th><th scope="col">الغرف</th><th scope="col">السعر يبدأ من</th><th scope="col">المتاح</th></tr></thead>
        <tbody>{ut}</tbody>
      </table>
    </div>
    <div class="plans">{plan}</div>
    <p class="disclaim">الأسعار بالجنيه المصري وتشمل الوحدة دون التشطيبات الداخلية الاختيارية. الأرقام أمثلة توضيحية.</p>
  </div>
</section>

<section class="band">
  <div class="wrap two">
    <div>
      {kicker("03", "الموقع والخدمات")}
      <h2>ما يوجد داخل المشروع</h2>
      <ul class="amen">{amen}</ul>
    </div>
    <figure class="side">
      {img(p['img3'], p['alt3'], '(max-width:760px) 100vw, 40vw', 2, 1200, 800)}
      <figcaption>صورة توضيحية لوحدة نموذجية</figcaption>
    </figure>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="shead">{kicker("04", "حالة الاستثمار")}<h2>لماذا هذا المشروع</h2></div>
    <div class="principles">{why}</div>
    <div class="riskbox"><h3>المخاطر</h3><p>{p['risks']}</p></div>
  </div>
</section>

<section class="ctaband"><div class="wrap cgrid">
  <div><h2>اطلب ملف {p['name']} كاملًا</h2><p>الجدوى المختصرة، جدول الوحدات المتاحة، خطة السداد، ونموذج العقد.</p></div>
  <div class="cact"><a class="btn btn-solid" href="../../contact/?project={p['slug']}">اطلب الملف</a><a class="btn btn-line" href="../../projects/">كل المشاريع</a></div>
</div></section>
"""
    return page(f"projects/{p['slug']}/", f"{p['name']} — {p['kind']} في {p['location']} | أصول",
                f"{p['lead'][:150]}",
                2, body, trail=[("المشاريع", "projects/"), (p["name"], None)],
                og_img=f"assets/img/{p['img']}-1200.jpg")
