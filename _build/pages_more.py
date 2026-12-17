# -*- coding: utf-8 -*-
"""About, team, process, FAQ, contact, English summary and 404."""
from config import page, img, kicker, stat_strip, SITE_SHORT, ADDR, PHONE_TXT, BASE
from data_invest import STATS, PROCESS, DOCS, TEAM, PARTNERS, FAQ, PRINCIPLES


def about():
    pr = "".join(f'<div class="pr"><h3>{t}</h3><p>{d}</p></div>' for t, d in PRINCIPLES)
    body = f"""
<section class="pagehead">
  <div class="wrap">
    {kicker("04", "عن الشركة")}
    <h1>شركة استثمار عقاري، لا شركة تسويق عقاري</h1>
    <p class="lead">تأسست أصول في 2009 في القاهرة. نعمل في ثلاث نقاط فقط: اختيار المشروع، إدارة التنفيذ، وإدارة خروج المستثمر في الموعد. لا نبيع وحدات لسكان، ولا نعمل بوسطاء عمولات.</p>
  </div>
</section>

<section class="band tight">
  <div class="wrap two rev">
    <figure class="side wide">
      {img('aerial-villas', 'منظر جوي لمجمع سكني بحدائق وملعب جولف', '(max-width:760px) 100vw, 52vw', 1, 1600, 900)}
      <figcaption>صورة توضيحية لموقع أحد المشروعات</figcaption>
    </figure>
    <div>
      <h2>كيف بدأت الشركة</h2>
      <div class="prose">
        <p>بدأت أصول بمشروع واحد في 2009 على أرض صغيرة في غرب القاهرة، برأس مال محدود وشركاء من الأصدقاء. الفكرة وقتها كانت بسيطة: حساب التكلفة كاملًا قبل البيع، وموعد تسليم يُعلن قبل التعاقد لا بعده.</p>
        <p>اليوم تُدير الشركة 12 مشروعًا بين سكني وتجاري وإداري، وأكثر من 3,850 وحدة مُسلَّمة. أغلب المستثمرين الحاليين جاءوا بترشيح من مستثمر سابق، وهو المقياس الذي نعتبره الأصدق.</p>
      </div>
    </div>
  </div>
</section>

{stat_strip(STATS)}

<section class="band">
  <div class="wrap">
    <div class="shead">{kicker("05", "طريقة العمل")}<h2>أربعة معايير تحكم كل قرار</h2>
      <p>نفس المعايير تُطبَّق على مشروع بـ 40 مليون ومشروع بـ 400 مليون. الفرق في الحجم لا في المنهج.</p></div>
    <div class="principles light">{pr}</div>
  </div>
</section>

<section class="band tint">
  <div class="wrap two">
    <div>
      {kicker("06", "الحوكمة")}
      <h2>من يراجع ومن يوافق</h2>
      <ul class="amen">
        <li><b>لجنة استثمار</b> من خمسة أعضاء توافق على كل مشروع قبل طرحه، وتوثق سبب القرار.</li>
        <li><b>مراجعة مالية خارجية</b> سنوية لحسابات كل شركة مشروع.</li>
        <li><b>حساب بنكي مستقل</b> لكل مشروع، ولا تُحوَّل أمواله إلى الشركة الأم.</li>
        <li><b>تقرير ربع سنوي</b> لكل مستثمر: التنفيذ، المصروفات، والتغيرات في الجدول الزمني.</li>
        <li><b>إفصاح عن المخاطر</b> قبل التعاقد، بما في ذلك سيناريو التأخير أو انخفاض سعر الخروج.</li>
      </ul>
    </div>
    <div>
      {kicker("07", "الشركاء")}
      <h2>من نعمل معهم</h2>
      <div class="partners">
        {''.join(f'<div class="pcard"><h3>{a}</h3><p>{b}</p></div>' for a, b in PARTNERS)}
      </div>
      <p class="disclaim">أسماء الشركاء محجوبة في هذا العرض التجريبي. لا شعارات ولا شركات حقيقية.</p>
    </div>
  </div>
</section>

<section class="ctaband"><div class="wrap cgrid">
  <div><h2>تعرّف على الفريق قبل المكالمة</h2><p>أربعة أدوار: التنفيذ، الاستثمار، المخاطر، والتنفيذ الهندسي.</p></div>
  <div class="cact"><a class="btn btn-solid" href="../team/">الفريق</a><a class="btn btn-line" href="../process/">كيف نعمل</a></div>
</div></section>
"""
    return page("about/", "عن الشركة — أصول للاستثمار العقاري",
                "أصول شركة استثمار عقاري تأسست 2009 في القاهرة: 12 مشروعًا، 3,850 وحدة مُسلَّمة، معايير استثمار وحوكمة معلنة.",
                1, body, trail=[("عن الشركة", None)], og_img="assets/img/aerial-villas-1600.jpg")


def team():
    cards = "".join(
        f'<article class="tcard"><span class="tini" aria-hidden="true">{n[0]}</span><h3>{n}</h3><span class="trole">{r}</span><p>{d}</p></article>'
        for n, r, d in TEAM)
    body = f"""
<section class="pagehead">
  <div class="wrap">
    {kicker("06", "الفريق")}
    <h1>أربعة أدوار، وأسماء توضيحية</h1>
    <p class="lead">هذه أسماء وأدوار تجريبية لتوضيح هيكل الفريق في شركة استثمار عقاري، وليست أشخاصًا حقيقيين. الصور غير مستخدمة لتفادي الإيحاء بأنهم فريق فعلي.</p>
  </div>
</section>

<section class="band"><div class="wrap"><div class="team">{cards}</div></div></section>

<section class="band tint">
  <div class="wrap two">
    <div>
      {kicker("07", "هيكل القرار")}
      <h2>من يقرر ماذا</h2>
      <div class="prose">
        <p>مدير الاستثمار يرشح المشروع بعد تقييم الطلب والسعر والتكلفة. مدير المخاطر يراجع العقد والإفصاح قبل الطرح. لجنة الاستثمار تصوت على الطرح. مدير التنفيذ يتولى المقاول والجدول الزمني بعد الموافقة.</p>
        <p>لا يستطيع أي دور منفرد الموافقة على مشروع أو تعديل هيكل الرسوم. التعديل يحتاج موافقة اللجنة وتوثيقًا في محضر.</p>
      </div>
    </div>
    <figure class="side">
      {img('meeting', 'اجتماع عمل حول طاولة بمستندات', '(max-width:760px) 100vw, 40vw', 1, 1200, 800)}
      <figcaption>صورة توضيحية لاجتماع لجنة الاستثمار</figcaption>
    </figure>
  </div>
</section>

<section class="ctaband"><div class="wrap cgrid">
  <div><h2>تحدث مع مدير الاستثمار</h2><p>مكالمة 20 دقيقة، بلا رسوم، وملخص مكتوب بعدها.</p></div>
  <div class="cact"><a class="btn btn-solid" href="../contact/">اطلب مكالمة</a></div>
</div></section>
"""
    return page("team/", "الفريق — أصول للاستثمار العقاري",
                "هيكل فريق شركة استثمار عقاري: التنفيذ، الاستثمار، المخاطر والالتزام، وإدارة التنفيذ الهندسي.",
                1, body, trail=[("الفريق", None)], og_img="assets/img/meeting-1200.jpg")


def process():
    steps = "".join(
        f"""<article class="step"><div class="sh"><span class="sn">{n}</span><h3>{t}</h3><span class="sd">{d}</span></div>
        <p>{desc}</p><ul>{''.join(f'<li>{x}</li>' for x in items)}</ul></article>"""
        for n, t, d, desc, items in PROCESS)
    docs = "".join(f'<div class="drow"><h3>{a}</h3><p>{b}</p></div>' for a, b in DOCS)
    body = f"""
<section class="pagehead">
  <div class="wrap">
    {kicker("05", "كيف نعمل")}
    <h1>من المكالمة الأولى إلى التقرير الختامي</h1>
    <p class="lead">خمس خطوات، ولكل خطوة مدة متوقعة ومخرجات مكتوبة. لا توقيع قبل أن يكون ملف المشروع كاملًا بين يديك.</p>
  </div>
</section>

<section class="band"><div class="wrap"><div class="steps5">{steps}</div></div></section>

<section class="band tint">
  <div class="wrap two">
    <div>
      {kicker("06", "المستندات")}
      <h2>ما تحصل عليه قبل التوقيع</h2>
      <div class="docs">{docs}</div>
    </div>
    <figure class="side">
      {img('docs', 'أشخاص يراجعون مستندات على طاولة اجتماع', '(max-width:760px) 100vw, 40vw', 1, 1200, 800)}
      <figcaption>صورة توضيحية</figcaption>
    </figure>
  </div>
</section>

<section class="band">
  <div class="wrap narrow">
    <div class="shead">{kicker("07", "حدود واضحة")}<h2>ما لا نفعله</h2></div>
    <div class="note-box">
      <ul>
        <li>لا نضمن عائدًا ثابتًا، ولا نستخدم كلمة «مضمون» في أي مستند.</li>
        <li>لا نقبل نقدًا ولا تحويلًا إلى حساب شخصي؛ التحويل يكون لحساب المشروع فقط.</li>
        <li>لا نبيع وحدات بغرض السكن العائلي؛ دورنا استثماري وتنفيذي.</li>
        <li>لا نمدد مدة صندوق دون موافقة كتابية من أغلبية المستثمرين.</li>
        <li>لا نعمل بوسطاء يتقاضون عمولة من المستثمر.</li>
      </ul>
    </div>
  </div>
</section>

<section class="ctaband"><div class="wrap cgrid">
  <div><h2>ابدأ بالمكالمة التعريفية</h2><p>20 دقيقة، بلا التزام، وتنتهي بملخص مكتوب.</p></div>
  <div class="cact"><a class="btn btn-solid" href="../contact/">اطلب مكالمة</a></div>
</div></section>
"""
    return page("process/", "كيف نعمل — أصول للاستثمار العقاري",
                "خمس خطوات من المكالمة التعريفية إلى التقرير الختامي: جلسة ملاءمة، مستندات، تعاقد وتحويل بنكي، ومتابعة ربع سنوية.",
                1, body, trail=[("كيف نعمل", None)], og_img="assets/img/docs-1200.jpg")


def faq():
    items = "".join(f'<details class="qa"><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in FAQ)
    body = f"""
<section class="pagehead">
  <div class="wrap">
    {kicker("07", "الأسئلة الشائعة")}
    <h1>الأسئلة التي تُسأل في أول مكالمة</h1>
    <p class="lead">أجبنا هنا عن الأسئلة المتكررة بصراحة، بما في ذلك السؤال الذي لا نحب الإجابة عنه: هل العائد مضمون؟</p>
  </div>
</section>
<section class="band"><div class="wrap narrow"><div class="faqlist">{items}</div></div></section>
<section class="ctaband"><div class="wrap cgrid">
  <div><h2>سؤالك غير موجود؟</h2><p>اكتبه في نموذج التواصل، وسيصل مع طلب المكالمة.</p></div>
  <div class="cact"><a class="btn btn-solid" href="../contact/">تواصل</a></div>
</div></section>
"""
    return page("faq/", "الأسئلة الشائعة — أصول للاستثمار العقاري",
                "أسئلة عن الحد الأدنى للاستثمار، توزيع الأرباح، الخروج المبكر، المستندات المطلوبة، الرسوم، وتأخر التسليم.",
                1, body, trail=[("الأسئلة الشائعة", None)])


def contact():
    opts_model = "".join(f'<option value="{m}">{m}</option>' for m in
                         ["صندوق تطوير", "استثمار مباشر بالوحدات", "محفظة إيجارية مُدارة", "لم أحدد بعد"])
    opts_budget = "".join(f'<option value="{b}">{b}</option>' for b in
                          ["500 ألف – مليون", "مليون – 3 ملايين", "3 – 6 ملايين", "أكثر من 6 ملايين"])
    opts_proj = "".join(f'<option value="{n}">{n}</option>' for n in ["رُبى", "مِرساة", "مُربَّع", "كل المشاريع"])
    body = f"""
<section class="pagehead">
  <div class="wrap">
    {kicker("08", "تواصل")}
    <h1>اطلب مكالمة تعريفية</h1>
    <p class="lead">املأ البيانات وسنجهّز لك رسالة واتساب جاهزة بنفس التفاصيل. المكالمة 20 دقيقة، وتنتهي بملخص مكتوب.</p>
  </div>
</section>

<section class="band">
  <div class="wrap contact-grid">
    <form class="cform" id="lead" novalidate>
      <div class="frow">
        <label>الاسم الكامل<input name="name" type="text" autocomplete="name" maxlength="80" required placeholder="مثال: نور فؤاد"></label>
        <label>رقم الموبايل<input name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="20" required placeholder="01xxxxxxxxx" dir="ltr"></label>
      </div>
      <div class="frow">
        <label>نموذج الاستثمار<select name="model">{opts_model}</select></label>
        <label>الميزانية التقريبية<select name="budget">{opts_budget}</select></label>
      </div>
      <div class="frow">
        <label>المشروع محل الاهتمام<select name="project" id="proj">{opts_proj}</select></label>
        <label>الوقت المناسب للمكالمة<select name="when"><option>صباحًا (10–12)</option><option>بعد الظهر (12–4)</option><option>مساءً (4–8)</option></select></label>
      </div>
      <label class="full">سؤال أو ملاحظة (اختياري)<textarea name="note" rows="3" maxlength="400" placeholder="مثال: أريد معرفة خطة السداد في مشروع رُبى"></textarea></label>
      <p class="ferr" id="ferr" hidden>اكتب الاسم ورقم موبايل صحيح (10 أرقام على الأقل).</p>
      <button class="btn btn-solid" type="submit">جهّز رسالة واتساب</button>
      <p class="fnote">هذا عرض تجريبي: لا يُرسل النموذج أي بيانات ولا يوجد إرسال فعلي. الرسالة تُجهَّز على جهازك فقط لتوضيح الشكل.</p>
    </form>
    <div class="cside">
      <div class="preview" id="preview" hidden>
        <div class="pv-head"><span>الرسالة الجاهزة</span><button type="button" class="btn btn-line btn-sm" id="copy">نسخ</button></div>
        <pre id="pvtext" dir="rtl"></pre>
        <p class="pv-note">انسخها وأرسلها على واتساب المكتب (رقم تجريبي في هذا العرض).</p>
      </div>
      <div class="cinfo">
        <h3>المكتب</h3>
        <p>{ADDR}</p>
        <p class="dim">السبت – الخميس، 10 صباحًا – 6 مساءً</p>
        <h3>قبل المكالمة</h3>
        <p>لو عندك سؤال محدد عن مشروع، اكتبه في الملاحظة وسيُضمَّن في الرسالة.</p>
        <h3>مدة الرد</h3>
        <p>يوم عمل واحد في المتوسط (تقديري).</p>
        <p class="dim">رقم الهاتف والعنوان أمثلة توضيحية، وغير مرتبطة بجهة حقيقية.</p>
      </div>
    </div>
  </div>
</section>
"""
    return page("contact/", "تواصل واطلب مكالمة — أصول للاستثمار العقاري",
                "اطلب مكالمة تعريفية 20 دقيقة: الاسم، الموبايل، نموذج الاستثمار، الميزانية، والمشروع محل الاهتمام، في رسالة واتساب جاهزة.",
                1, body, trail=[("تواصل", None)])


def en():
    from data_invest import MODELS
    from data_projects import PROJECTS
    models = ""
    for m in MODELS:
        rows = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in m["rows_en"])
        models += (f'<div class="mcard"><span class="mnum">{m["num"]}</span><h3>{m["en"]}</h3>'
                   f'<p>{m["short_en"]}</p><dl class="mini">{rows}</dl></div>')
    projs = "".join(
        f'<tr><th scope="row">{p["name_en"]}</th><td>{p["kind_en"]}</td><td>{p["delivery_en"]}</td><td>{p["min_invest_en"]}</td></tr>'
        for p in PROJECTS)
    body = f"""
<section class="pagehead">
  <div class="wrap">
    <p class="kicker"><span class="kn">Osoul</span><span>Real estate investment · New Cairo</span></p>
    <h1>Real estate investment with a stated structure and a stated exit.</h1>
    <p class="lead">Osoul is a Cairo-based real estate investment company. We select the land and the project, manage delivery, and exit investors on a date agreed at the start. Three models, three horizons, and a project file you read before you sign anything.</p>
  </div>
</section>

<section class="band tight">
  <div class="wrap">
    <dl class="facts">
      <div><dt>Founded</dt><dd>2009</dd></div>
      <div><dt>Projects</dt><dd>12</dd></div>
      <div><dt>Assets under management</dt><dd>EGP 4.2 bn</dd></div>
      <div><dt>Units delivered</dt><dd>3,850</dd></div>
      <div><dt>On-time delivery</dt><dd>96%</dd></div>
      <div><dt>Head office</dt><dd>Fifth Settlement, New Cairo</dd></div>
    </dl>
  </div>
</section>

<section class="band"><div class="wrap">
  <div class="shead"><p class="kicker"><span class="kn">01</span><span>Investment models</span></p><h2>How we invest</h2></div>
  <div class="models en">{models}</div>
</div></section>

<section class="band tint"><div class="wrap">
  <div class="shead"><p class="kicker"><span class="kn">02</span><span>Current projects</span></p><h2>Three assets, three horizons</h2></div>
  <div class="tablewrap"><table class="spec-table slim">
    <thead><tr><th scope="col">Project</th><th scope="col">Type</th><th scope="col">Delivery</th><th scope="col">From</th></tr></thead>
    <tbody>{projs}</tbody></table></div>
  <p class="disclaim">Project pages are in Arabic. Names, prices and dates are examples.</p>
</div></section>

<section class="band"><div class="wrap narrow">
  <div class="shead"><p class="kicker"><span class="kn">03</span><span>Process</span></p><h2>From the first call to the closing report</h2></div>
  <ol class="steps en">
    <li><span class="sn">01</span><b>Intro call</b><em>20 minutes, no fee</em></li>
    <li><span class="sn">02</span><b>Fit session</b><em>Horizon, liquidity, risk profile</em></li>
    <li><span class="sn">03</span><b>Documents</b><em>Feasibility, fees, draft contract</em></li>
    <li><span class="sn">04</span><b>Contract and transfer</b><em>Project account only</em></li>
    <li><span class="sn">05</span><b>Reporting</b><em>Quarterly, plus site visits</em></li>
  </ol>
  <div class="note-box"><h3>What we do not promise</h3>
    <ul><li>No guaranteed return. Targets depend on exit price or occupancy, and can be negative.</li>
    <li>No cash payments; transfers go to the project account only.</li>
    <li>No early redemption in a closed development fund without an approved buyer for the share.</li></ul>
  </div>
  <p class="disclaim">Portfolio demo for a fictional company. Names, projects, prices and figures are examples, not an offer. The enquiry form is on the <a href="../contact/">Arabic contact page</a>.</p>
</div></section>
"""
    return page("en/", "Osoul — Real estate investment in Cairo",
                "Osoul is a fictional Cairo real estate investment company: development funds, direct unit investment and managed rental portfolios.",
                1, body, trail=[("English", None)], lang="en", og_img="assets/img/hero-compound-1600.jpg")


def notfound():
    body = f"""
<section class="pagehead nf">
  <div class="wrap">
    {kicker("404", "الصفحة غير موجودة")}
    <h1>هذه الصفحة غير موجودة</h1>
    <p class="lead">الرابط قد يكون قديمًا أو مكتوبًا بشكل مختلف. من هنا يمكنك المتابعة:</p>
    <div class="hact">
      <a class="btn btn-solid" href="{BASE}/">الرئيسية</a>
      <a class="btn btn-line" href="{BASE}/projects/">المشاريع</a>
      <a class="btn btn-line" href="{BASE}/invest/">نماذج الاستثمار</a>
      <a class="btn btn-line" href="{BASE}/contact/">تواصل</a>
    </div>
  </div>
</section>
"""
    return page("404.html", "الصفحة غير موجودة — أصول", "الصفحة المطلوبة غير موجودة.", 0, body, base=True)
