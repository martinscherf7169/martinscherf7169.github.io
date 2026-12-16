"""T50: 2027 planner pages in English (hub /en/2027-planners/ + one page per search intent).
Every page: page previews of the real PDF, a section that only that page has (computed 2027 data or a worked plan),
FAQ (FAQPage), Product + BreadcrumbList schema and buy buttons to the checkout with utm_source=sitio.
Called from build.py: t50.construir(build)."""
import calendar
import datetime as dt
import html

E = html.escape
K = "planner_en"
HUB = "/en/2027-planners/"
Y = 2027
MES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
DIA = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
US = [(dt.date(2027, 1, 1), "New Year's Day"), (dt.date(2027, 1, 18), "Martin Luther King Jr. Day"),
      (dt.date(2027, 2, 15), "Washington's Birthday (Presidents' Day)"), (dt.date(2027, 5, 31), "Memorial Day"),
      (dt.date(2027, 6, 18), "Juneteenth (observed; June 19 is a Saturday)"),
      (dt.date(2027, 7, 5), "Independence Day (observed; July 4 is a Sunday)"), (dt.date(2027, 9, 6), "Labor Day"),
      (dt.date(2027, 10, 11), "Columbus Day"), (dt.date(2027, 11, 11), "Veterans Day"), (dt.date(2027, 11, 25), "Thanksgiving Day"),
      (dt.date(2027, 12, 24), "Christmas Day (observed; Dec 25 is a Saturday)"),
      (dt.date(2027, 12, 31), "New Year's Day 2028 (observed; Jan 1, 2028 is a Saturday)")]
USD = {d for d, _ in US}
OPM = ("OPM: Federal holidays", "https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/")


def tabla(cab, filas, num=()):
    th = "".join(f'<th{" class=n" if i in num else ""}>{c}</th>' for i, c in enumerate(cab))
    tb = "".join("<tr>" + "".join(f'<td{" class=n" if i in num else ""}>{c}</td>' for i, c in enumerate(f)) + "</tr>" for f in filas)
    return f'<div class="tblw"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'


def wd(a, b, sin_fer=False):
    n, d = 0, a
    while d <= b:
        if d.weekday() < 5 and not (sin_fer and d in USD):
            n += 1
        d += dt.timedelta(days=1)
    return n


def ult(m):
    return dt.date(Y, m, calendar.monthrange(Y, m)[1])


def tabla_meses():
    f = []
    for m in range(1, 13):
        a, b = dt.date(Y, m, 1), ult(m)
        f.append((MES[m - 1], DIA[a.weekday()], str(wd(a, b)), str(wd(a, b, True)),
                  str(sum(1 for d in range(1, b.day + 1) if dt.date(Y, m, d).weekday() == 0))))
    return tabla(["Month", "Starts on", "Weekdays", "Workdays (minus US federal holidays)", "Mondays"], f, (2, 3, 4))


def tabla_us():
    return tabla(["Date", "Day", "Federal holiday"], [(f"{MES[d.month-1][:3]} {d.day}", DIA[d.weekday()], E(n)) for d, n in US])


def semana_iso(d):
    return d.isocalendar()[1]


L0 = dt.date(2026, 12, 28)   # Monday of the planner's week 1


def semana_pl(d):
    """Week number as printed in the planner (week 1 = Dec 28, 2026 – Jan 3, 2027)."""
    return (d - L0).days // 7 + 1


def semanas_mes():
    out = {}
    for i in range(53):
        jue = L0 + dt.timedelta(days=7 * i + 3)
        out[jue.month if jue.year == Y else 1] = out.get(jue.month if jue.year == Y else 1, 0) + 1
    return out


def tabla_trimestres():
    f = []
    for q in range(4):
        a, b = dt.date(Y, q * 3 + 1, 1), ult(q * 3 + 3)
        f.append((f"Q{q+1}", f"{MES[q*3][:3]} 1 – {MES[q*3+2][:3]} {b.day}", str(wd(a, b)), str(wd(a, b, True))))
    return tabla(["Quarter", "Dates", "Weekdays", "Workdays (minus US federal holidays)"], f, (2, 3))


def tabla_paydays():
    # Biweekly paydays on Fridays starting Jan 8, 2027
    d, f = dt.date(2027, 1, 8), {}
    while d.year == Y:
        f.setdefault(d.month, []).append(d.day)
        d += dt.timedelta(days=14)
    rows = [(MES[m - 1], ", ".join(map(str, v)), "<b>3 paydays</b>" if len(v) == 3 else "2") for m, v in sorted(f.items())]
    return tabla(["Month", "Friday paydays (every 2 weeks from Jan 8)", "Count"], rows), [MES[m - 1] for m, v in f.items() if len(v) == 3]


def school_weeks():
    a = dt.date(2027, 8, 30)   # example: school starts Monday Aug 30, 2027
    rows, d, n = [], a, 0
    fin = dt.date(2027, 12, 17)
    while d <= fin:
        n += 1
        d += dt.timedelta(days=7)
    for m in range(8, 13):
        mondays = [x for x in range(1, ult(m).day + 1) if dt.date(Y, m, x).weekday() == 0 and dt.date(Y, m, x) >= a and dt.date(Y, m, x) <= fin]
        rows.append((MES[m - 1], str(len(mondays)), ", ".join(map(str, mondays)) or "—"))
    return n, tabla(["Month", "Teaching weeks (Mon start)", "Mondays"], rows, (1,))


def prev(imgs):
    return '<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">' + "".join(
        f'<figure class="rv d{i % 3}" style="margin:0"><img src="/img/planner-en-page-{f}.webp" alt="{E(a)}" width="695" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:10px;box-shadow:0 6px 24px rgba(0,0,0,.12)"><figcaption style="font-size:.9em;margin-top:6px">{E(a)}</figcaption></figure>'
        for i, (f, a) in enumerate(imgs)) + "</div>"


ALT = {"yearly": "2027 yearly calendar page with US federal holidays marked", "monthly": "January 2027 monthly planner page",
       "weekly": "2027 weekly planner page (Monday start)", "habits": "Monthly goals and habit tracker page",
       "budget": "Monthly budget page: income, bills and spending", "goals": "My 2027 goals page", "holidays": "US federal holidays 2027 page",
       "bills": "Bills, installments and subscriptions tracker"}


def P(slug, kw, title, desc, h1, lead, imgs, cuerpo, faq, chips, rel, fuentes=()):
    return dict(slug=slug, kw=kw, title=title, desc=desc, h1=h1, lead=lead, imgs=imgs, cuerpo=cuerpo, faq=faq, chips=chips, rel=rel, fuentes=list(fuentes))


INC = ("<ul><li>102 pages: cover, contents, personal info, 2027 yearly calendar, holidays, year at a glance, goals, yearly money overview, bills tracker</li>"
       "<li>For each month: a full monthly calendar, a goals + habit tracker page, a money page and its weekly pages (53 weeks, Monday start)</li>"
       "<li>Two editions: <b>US federal holidays</b> marked (observed dates) and <b>blank</b> for any country</li>"
       "<li>Each edition in <b>A4</b>, <b>US Letter</b> and a <b>hyperlinked tablet PDF</b> (month tabs, tap a week to open it)</li></ul>")


def paginas():
    tm = tabla_meses()
    pay, tres = tabla_paydays()
    nsch, tsch = school_weeks()
    total_wd, total_wk = wd(dt.date(Y, 1, 1), dt.date(Y, 12, 31)), wd(dt.date(Y, 1, 1), dt.date(Y, 12, 31), True)
    Q = lambda q, a: (q, f"<p>{a}</p>")
    return [
        P("printable-planner-2027", "2027 printable planner", "2027 Printable Planner PDF (A4 & US Letter) · Yearly, Monthly, Weekly",
          "Printable 2027 planner PDF in US Letter and A4: yearly calendar, 12 monthly calendars, 53 weekly pages, goals, habits and budget pages. Print only the pages you need.",
          "2027 printable planner (PDF, US Letter and A4)",
          "A clean, ink-friendly 2027 planner you print at home: the whole year, every month and every week, plus goals, habits and money pages.",
          ["yearly", "monthly", "weekly"],
          f"""<h2>What you print</h2>{INC}
<h2>How to print it without wasting paper</h2><ol><li>Print pages 1–9 once (calendar, holidays, goals, yearly money, bills).</li><li>Each month, print only that month's 4–7 pages: monthly calendar, goals &amp; habits, money and its weeks.</li>
<li>Print at <b>100% / Actual size</b>. For a half-size planner, print 2 pages per sheet and fold.</li><li>Punch and put it in a binder, or staple each month.</li></ol>
<h2>Pages per month in 2027</h2><p>Weeks go with the month that has their Thursday (ISO rule), so a month has 4 or 5 weekly pages:</p>
{tabla(["Month", "Weekly pages", "Pages to print"], [(MES[m-1], str(n), str(n + 3)) for m, n in sorted(semanas_mes().items())], (1, 2))}
<p>Week 1 (Dec 28, 2026 – Jan 3, 2027) is printed with January so you can start the year on day one.</p>""",
          [Q("What paper size is it?", "Both: every edition comes as US Letter (8.5×11 in) and A4 (210×297 mm). Use Letter in the US and Canada, A4 elsewhere."),
           Q("Is it black and white friendly?", "Yes. It uses a light teal accent and thin lines; it prints fine in grayscale."),
           Q("Can I print it more than once?", "Yes, as many times as you like for personal use."),
           Q("Is it a physical product?", "No. It's an instant PDF download; nothing is shipped.")],
          ["US Letter + A4", "102 pages", "Print only what you need"], ["weekly-planner-2027", "monthly-planner-2027", "planner-2027-pdf-a4-letter"]),
        P("weekly-planner-2027", "2027 weekly planner", "2027 Weekly Planner PDF · 53 Monday-Start Weekly Pages (Printable + Digital)",
          "2027 weekly planner with 53 Monday-start weekly pages, a priorities box and holidays on the day. Printable (Letter/A4) or digital for GoodNotes.",
          "2027 weekly planner: 53 weekly pages, Monday start",
          "One page per week, all 53 of them, with a box for each day and your 3–7 priorities for the week.",
          ["weekly", "monthly", "yearly"],
          f"""<h2>Each weekly page</h2><ul><li>Week number and date range (e.g. “Week 13 · March 22–28, 2027”)</li><li>Monday to Saturday boxes with writing lines, Sunday highlighted</li>
<li>A <b>Priorities this week</b> checklist</li><li>US federal holidays printed on the day in the US edition (e.g. Monday, Sep 6 · Labor Day)</li><li>In the tablet PDF, a tab back to the month</li></ul>
<h2>2027 weeks that include a federal holiday</h2>{tabla(["Week", "Dates", "Holiday"], [(f"Week {semana_pl(d)}", f"{MES[(d - dt.timedelta(days=d.weekday())).month-1][:3]} {(d - dt.timedelta(days=d.weekday())).day} – {MES[(d + dt.timedelta(days=6-d.weekday())).month-1][:3]} {(d + dt.timedelta(days=6-d.weekday())).day}", E(n)) for d, n in US])}
<p>That's 12 short weeks in the US edition: plan 4 workdays, not 5, in those weeks.</p>
<h2>A 15-minute Sunday planning routine</h2><ol><li>Look at the monthly page and copy this week's fixed dates.</li><li>Write 3 priorities. If a fourth appears, something else leaves.</li><li>Give each priority a day and a time.</li><li>Friday: tick what's done and move the rest.</li></ol>""",
          [Q("Does the week start on Monday or Sunday?", "Monday (ISO 8601). Sundays are highlighted so they're easy to spot. There's no Sunday-start version yet."),
           Q("How many weeks does the 2027 planner have?", "53 weekly pages: from Dec 28, 2026 to Jan 2, 2028, so the first and last days of the year are both covered."),
           Q("Is there a daily page?", "No. The weekly page gives each day its own box with lines; for most people that replaces a daily page."),
           Q("Can I use only the weekly pages?", "Yes. Print just the weeks, or jump between them with the tabs in the tablet PDF.")],
          ["53 weeks", "Monday start", "Priorities box"], ["monthly-planner-2027", "digital-planner-2027-goodnotes", "student-planner-2027"]),
        P("monthly-planner-2027", "2027 monthly planner", "2027 Monthly Planner PDF · 12 Monthly Calendars + Goals, Habits & Budget",
          "2027 monthly planner: a full calendar page for each month, plus a goals and habit tracker page and a money page every month. Printable and digital.",
          "2027 monthly planner: 12 months, 3 pages each",
          "Every month gets three pages: a full calendar with notes and holidays, a goals and habit tracker, and a money page.",
          ["monthly", "habits", "budget"],
          f"""<h2>The 3 monthly pages</h2><ol><li><b>Monthly calendar</b>: 7-column grid (Mon–Sun), week numbers you can tap to open the week, notes and “holidays this month”.</li>
<li><b>Goals &amp; habits</b>: goals for the month, a habit tracker for every day of the month, important dates and “how it went”.</li><li><b>Money</b>: income, fixed bills with due dates, variable spending, installments and a month summary.</li></ol>
<h2>2027 month by month</h2><p>2027 starts on a Friday and has {total_wd} weekdays; minus the 12 US federal holidays (observed) that's {total_wk} workdays.</p>{tm}
<p>February has the fewest workdays (19 in the US). August has none of the federal holidays: a good month for big projects.</p>""",
          [Q("Does it include a 2027 yearly calendar too?", "Yes, a one-page 2027 calendar plus a year-at-a-glance page for birthdays and trips."),
           Q("Are the holidays on the monthly pages?", "In the US edition, yes: each federal holiday is shaded and named in its day box. The blank edition has none."),
           Q("Can I print just the monthly pages?", "Yes. They are pages 10, 17, 25… (the contents page lists them); in the tablet PDF tap the month tabs.")],
          ["12 monthly calendars", "Habit tracker", "Money page"], ["weekly-planner-2027", "yearly-planner-2027", "budget-planner-2027"]),
        P("digital-planner-2027-goodnotes", "2027 digital planner goodnotes", "2027 Digital Planner for GoodNotes & Notability · Hyperlinked PDF",
          "Hyperlinked 2027 digital planner PDF for GoodNotes, Notability, Noteshelf, Xodo or Samsung Notes: month tabs, tap a week to open it. iPad and Android tablets.",
          "2027 digital planner for GoodNotes (hyperlinked PDF)",
          "The tablet edition has month tabs on every page and links from each month to its weeks, so you move around the year in one tap.",
          ["monthly", "weekly", "yearly"],
          """<h2>How the links work</h2><ul><li>Right-edge tabs on every page: YEAR, JAN … DEC, NOTES</li><li>On the yearly calendar, tap a month name to open it</li><li>On a monthly page, tap the week label on the left to open that week</li><li>On a weekly page, tap the month name (top right) to go back</li><li>The contents page links to every section</li></ul>
<h2>Import it in 4 steps (GoodNotes)</h2><ol><li>Download the ZIP on your iPad (Files app) and tap it to unzip.</li><li>Open GoodNotes → <b>New</b> → <b>Import</b> → choose <code>2027-Planner-US-Holidays-digital-tablet.pdf</code>.</li><li>To follow a link, switch to <b>read-only</b> mode (or tap with your finger while the pen is off).</li><li>Write with the pen tool; your notes stay on the page.</li></ol>
<h2>Which apps work</h2>""" + tabla(["App", "Device", "Links work?"], [("GoodNotes 6", "iPad, Mac, Android", "Yes (read-only mode)"), ("Notability", "iPad", "Yes"), ("Noteshelf", "iPad, Android", "Yes"), ("Samsung Notes", "Galaxy Tab", "Yes (import PDF)"), ("Xodo / Adobe Acrobat", "Any tablet", "Yes"), ("reMarkable / Kindle Scribe", "E-ink", "Yes on recent firmware")]),
          [Q("Is this a GoodNotes template file (.goodnotes)?", "It's a PDF, which GoodNotes imports natively. PDFs also work in every other note app, so you're not locked in."),
           Q("Does it work on Android?", "Yes: Samsung Notes, Noteshelf, Xodo and GoodNotes for Android open hyperlinked PDFs."),
           Q("Is the digital version also printable?", "The ZIP has the printable A4 and US Letter PDFs too; the tablet one has tabs on the side, so print the others.")],
          ["Hyperlinked", "iPad + Android", "Month tabs"], ["weekly-planner-2027", "student-planner-2027", "printable-planner-2027"]),
        P("teacher-planner-2027", "2027 teacher planner", "2027 Teacher Planner PDF · Fall Semester Weeks, Monthly + Weekly Pages",
          "2027 planner for teachers: count teaching weeks for the fall 2027 semester, plan units by week and use monthly and weekly pages for lessons and deadlines.",
          "2027 planner for teachers",
          "Plan units by week and keep track of grading, meetings and parent calls in one planner that follows the calendar year.",
          ["weekly", "monthly", "yearly"],
          f"""<h2>Fall 2027: count your teaching weeks</h2><p>Example: school starts Monday, Aug 30, 2027 and the semester ends Friday, Dec 17. That's <b>{nsch} weeks</b>, with Labor Day (Sep 6), Columbus Day (Oct 11), Veterans Day (Nov 11) and Thanksgiving (Nov 25) inside it.</p>{tsch}
<p>Check your district calendar: many schools also close the Friday after Thanksgiving and for fall break. Cross those days out on the monthly pages first.</p>
<h2>How teachers use it</h2><ul><li><b>Year at a glance</b>: terms, testing windows, report-card dates</li><li><b>Monthly page</b>: meetings, field trips, parent nights</li><li><b>Weekly page</b>: one box per day for lessons; the priorities box for grading and copies</li><li><b>Notes</b>: seating plans, IEP reminders (no student data in shared spaces)</li></ul>
<p>Need class rosters and grade sheets? This is a calendar planner, not a gradebook; see the <a href="/en/2027-planner-by-use/teachers/">teacher planning guide</a> for a term plan.</p>""",
          [Q("Does it follow the school year (Aug–Jul)?", "No, it runs January–December 2027 (plus Dec 28–31, 2026). For a 2027–28 school year you'd use the Aug–Dec pages and a 2028 planner later."),
           Q("Does it have lesson-plan pages?", "The weekly pages work as a simple lesson plan (one box per day). It has no gradebook or attendance grid."),
           Q("Can I use it on my iPad in class?", "Yes, the hyperlinked tablet PDF works in GoodNotes and Notability.")],
          ["Week counts", "Holidays marked", "Printable or iPad"], ["student-planner-2027", "weekly-planner-2027", "goal-planner-2027"]),
        P("student-planner-2027", "2027 student planner", "2027 Student Planner PDF · Weekly Pages, Deadlines & Study Habits",
          "2027 student planner for college and high school: weekly pages for classes and deadlines, monthly exam calendar, habit tracker for study hours. Printable or iPad.",
          "2027 student planner",
          "Write every deadline once on the monthly page, then plan the study hours on the weekly page. Works for college and high school.",
          ["weekly", "habits", "monthly"],
          """<h2>A deadline-proof system in 3 pages</h2><ol><li><b>Monthly page</b>: on day one of the semester, copy every exam and due date from your syllabi.</li><li><b>Weekly page</b>: each Sunday, give every deadline in the next 14 days a study block.</li><li><b>Habit tracker</b>: track study hours, sleep and workouts every day.</li></ol>
<h2>Worked example: one exam, backwards</h2>""" + tabla(["When", "What"], [("Exam: Thu Oct 14, 2027", "Biology midterm"), ("Week of Oct 4", "Make the summary sheet (2 × 45 min)"), ("Week of Oct 11", "Practice tests Mon + Tue, review Wed"), ("Sep 27 – Oct 1", "Finish all readings"), ("Monthly page", "Write the exam on Oct 14 and a reminder on Oct 4")]) + """
<h2>Spring and fall 2027 in one planner</h2><p>It runs January–December, so spring 2027 and fall 2027 semesters fit in one file. Summer months work for internships or classes.</p>""",
          [Q("Is it for college or high school?", "Both. It's undated by school, so any schedule fits."),
           Q("Does it have a class schedule grid?", "No timetable grid; use the notes pages for your weekly class schedule."),
           Q("Can I use it on an iPad with GoodNotes?", "Yes, the tablet PDF is hyperlinked (month tabs and week links).")],
          ["Deadlines", "Habit tracker", "iPad-ready"], ["teacher-planner-2027", "digital-planner-2027-goodnotes", "weekly-planner-2027"]),
        P("mom-planner-2027", "2027 planner for moms", "2027 Planner for Moms · Family Calendar, Meals, Bills & Weekly Plan (PDF)",
          "2027 planner for moms and busy families: family dates on the monthly page, weekly plan with priorities, bills and household budget pages. Printable PDF.",
          "2027 planner for moms and busy families",
          "School events, appointments, birthdays, bills and the weekly to-do list in one place, so nothing lives only in your head.",
          ["weekly", "bills", "monthly"],
          f"""<h2>The family system</h2><ul><li><b>Year at a glance</b>: every birthday, school break, vaccine and renewal date for the year</li><li><b>Monthly page</b>: appointments, school events and who drives</li>
<li><b>Weekly page</b>: meals in each day box, three family priorities in the checklist</li><li><b>Bills tracker</b>: due dates, installments and subscriptions you pay every month</li></ul>
<h2>2027 dates families plan around (US)</h2>{tabla(["Date", "What"], [("Mon, Jan 18", "MLK Day: most schools closed"), ("Mon, Feb 15", "Presidents' Day: many schools closed"), ("Sun, Mar 28", "Easter Sunday"), ("Sun, May 9", "Mother's Day"), ("Mon, May 31", "Memorial Day"), ("Sun, Jun 20", "Father's Day"), ("Mon, Jul 5", "Independence Day observed"), ("Mon, Sep 6", "Labor Day"), ("Sun, Oct 31", "Halloween"), ("Thu, Nov 25", "Thanksgiving")])}
<p>Mother's Day is the second Sunday in May and Father's Day the third Sunday in June (May 9 and June 20 in 2027).</p>""",
          [Q("Is there a meal planner?", "There's no separate meal page; most families write dinners in the weekly day boxes. One week fits on one page."),
           Q("Can my partner use it too?", "Print the monthly page and put it on the fridge, or share the PDF on a tablet."),
           Q("Does it help with the family budget?", "Yes: each month has a money page and the bills tracker lists due dates and subscriptions.")],
          ["Family calendar", "Bills tracker", "Weekly plan"], ["budget-planner-2027", "weekly-planner-2027", "us-holidays-planner-2027"]),
        P("small-business-planner-2027", "2027 small business planner", "2027 Small Business Planner PDF · Quarterly Goals, Paydays & Weekly Plan",
          "2027 planner for small business owners: quarterly workdays, biweekly payday months, monthly money pages, goals and weekly priorities. Printable and digital.",
          "2027 planner for small business owners",
          "Set quarterly targets, see which months have an extra payroll, and plan the week around the work that brings in money.",
          ["goals", "budget", "weekly"],
          f"""<h2>2027 quarters</h2>{tabla_trimestres()}
<h2>Biweekly payroll: the 3-payday months</h2>{pay}<p>With Friday paydays every two weeks from Jan 8, <b>{" and ".join(tres)}</b> have three paydays. Mark them on the monthly pages now so cash flow isn't a surprise.</p>
<h2>How owners use the planner</h2><ul><li>Goals page: 1 revenue target and 2 business goals for the year</li><li>Monthly money page: income, fixed costs, installments, what's left</li><li>Weekly priorities: 3 tasks that bring in money before admin</li></ul>
<p>Want spreadsheets instead? See the <a href="/en/small-business-spreadsheet-bundle/">Small Business Spreadsheet Bundle</a>.</p>""",
          [Q("Is this accounting software?", "No. It's a paper/PDF planner for goals, dates and a simple monthly money view. Keep your books in your accounting tool."),
           Q("Why does the payday table matter?", "With biweekly payroll, two months a year have three paydays; payroll costs are 50% higher those months."),
           Q("Can I use it for a side hustle?", "Yes; the money pages work for any income source.")],
          ["Quarterly view", "Payday months", "Weekly priorities"], ["goal-planner-2027", "budget-planner-2027", "monthly-planner-2027"]),
        P("goal-planner-2027", "2027 goal planner", "2027 Goal Planner PDF · Yearly Goals, Monthly Targets & Habit Tracker",
          "2027 goal planner: write your yearly goals, break them into monthly targets and track daily habits on every month. Printable and digital PDF.",
          "2027 goal planner: from yearly goals to daily habits",
          "Pick a word for the year, set goals in 6 areas, break each one into monthly targets and track the habits that get you there.",
          ["goals", "habits", "monthly"],
          """<h2>The goal pages</h2><ul><li><b>My 2027 goals</b>: word of the year + goals for health, work/study, money, relationships, learning and travel</li><li><b>Every month</b>: goals for the month, a habit tracker with a box for every day, and “did I hit my goal?”</li><li><b>Every week</b>: priorities box to turn the month's goal into this week's tasks</li></ul>
<h2>Worked example: “read 24 books in 2027”</h2>""" + tabla(["Level", "Target"], [("Year", "24 books"), ("Quarter", "6 books"), ("Month", "2 books (habit: read 20 pages a day)"), ("Week", "140 pages; priority box: “finish chapter 4–9”"), ("Day", "Tick the habit tracker")]) + """
<p>Goals with a number and a date get done more often than vague ones; the monthly review asks “did I hit my goal?” so you adjust early.</p>
<p>Prefer a spreadsheet with automatic progress? See the <a href="/en/goal-tracker-2027/">2027 Goal &amp; Habit Tracker</a>.</p>""",
          [Q("How many goals should I set?", "Three to five for the year. The page has 6 areas, but you don't need a goal in each."),
           Q("Does it track habits?", "Yes, every month has a habit tracker with one row per habit and one box per day."),
           Q("Is it dated?", "Yes, it's a dated 2027 planner (Jan 1–Dec 31, 2027).")],
          ["6 life areas", "Monthly targets", "Habit tracker"], ["small-business-planner-2027", "student-planner-2027", "yearly-planner-2027"]),
        P("budget-planner-2027", "2027 budget planner", "2027 Budget Planner PDF · Monthly Budget, Bills Tracker & Savings Goal",
          "Printable 2027 budget planner: a money page every month (income, bills, spending, installments), yearly savings goal, bills and subscriptions tracker.",
          "2027 budget planner (printable)",
          "A paper budget for every month of 2027: what comes in, what's due, what you spent and what you saved, next to your calendar.",
          ["budget", "bills", "goals"],
          f"""<h2>The money pages</h2><ul><li><b>Finances 2027</b>: income, expenses, savings and investments for all 12 months on one page, plus your savings goal</li><li><b>Bills and installments</b>: each payment with a tick box per month, and your subscriptions with debit day</li>
<li><b>Monthly money page</b>: income, fixed bills with due dates, variable spending, installments and a month summary</li></ul>
<h2>Worked example: a 50/30/20 month</h2>{tabla(["Bucket", "Share", "On $3,600 take-home"], [("Needs (rent, utilities, groceries, minimum payments)", "50%", "$1,800"), ("Wants (eating out, subscriptions, hobbies)", "30%", "$1,080"), ("Savings and extra debt payments", "20%", "$720"), ("<b>Total</b>", "100%", "<b>$3,600</b>")], (1, 2))}
<p>Try your own numbers with the free <a href="/en/tools/">budget calculators</a>, then copy the result to the monthly money page.</p>
<h2>Paper or spreadsheet?</h2><p>Paper makes you look at every number once a month. If you want automatic totals and charts, use a spreadsheet; many people do both.</p>""",
          [Q("Is it a spreadsheet?", "No, it's a printable/digital PDF. You write the numbers by hand (or with a pen on a tablet)."),
           Q("Which currency?", "Any; the pages have no currency symbols."),
           Q("Does it track debt?", "The installments table tracks each payment plan month by month.")],
          ["Monthly money page", "Bills tracker", "Any currency"], ["mom-planner-2027", "small-business-planner-2027", "monthly-planner-2027"]),
        P("us-holidays-planner-2027", "2027 planner with holidays", "2027 Planner with US Federal Holidays (Observed Dates) · Printable PDF",
          "2027 planner with all US federal holidays marked on the yearly, monthly and weekly pages, including observed dates (Juneteenth, July 4, Christmas, New Year's).",
          "2027 planner with US holidays",
          "All 11 federal holidays are already on every page, with the observed dates OPM uses when a holiday falls on a weekend.",
          ["holidays", "yearly", "monthly"],
          f"""<h2>US federal holidays 2027</h2>{tabla_us()}
<p>Three holidays fall on a Saturday or Sunday in 2027 (Juneteenth, Independence Day and Christmas), so they're observed on the nearest weekday. New Year's Day 2028 is a Saturday, so it is observed on <b>Friday, Dec 31, 2027</b>.</p>
<h2>Where they appear</h2><ul><li>Red dots on the yearly calendar</li><li>Shaded day with the name on the monthly page, and a “holidays this month” list</li><li>Holiday name in the day box of the weekly page</li><li>A full holidays page with room for state, school and company days off</li></ul>""",
          [Q("Are state holidays included?", "No, only federal holidays. Write state days (e.g. Cesar Chavez Day, Patriots' Day) on the holidays page."),
           Q("Why is Christmas on Dec 24?", "Christmas 2027 is a Saturday, so federal employees get Friday, Dec 24 off. Both days are shown as such."),
           Q("I'm not in the US. Is there a version without holidays?", "Yes, the ZIP includes a blank edition with no holidays.")],
          ["11 federal holidays", "Observed dates", "Blank edition too"], ["monthly-planner-2027", "mom-planner-2027", "yearly-planner-2027"], [OPM]),
        P("planner-2027-pdf-a4-letter", "2027 planner pdf", "2027 Planner PDF Download · A4, US Letter or Tablet: Which One to Use",
          "Which 2027 planner PDF to use: US Letter vs A4 vs tablet, how to print A5 or half-letter size, file sizes and what's in the download.",
          "2027 planner PDF: A4, US Letter or tablet?",
          "Same 102 pages, three files. Here's which one to open for printing, for a binder, for a half-size planner or for your iPad.",
          ["yearly", "weekly", "goals"],
          """<h2>Pick your file</h2>""" + tabla(["You want…", "Use this file", "Print setting"], [("Letter binder (US, Canada)", "US-Letter.pdf", "100%, Letter"), ("A4 binder", "A4.pdf", "100%, A4"), ("Half-letter (5.5×8.5 in) planner", "US-Letter.pdf", "2 pages per sheet, then cut"), ("A5 planner", "A4.pdf", "2 pages per sheet, then cut"), ("iPad / Android / e-ink", "digital-tablet.pdf", "Don't print; import into your app")]) + f"""
<h2>What's in the download</h2>{INC}<p>Plus a short user guide (PDF) and a README. The ZIP is about 4 MB.</p>""",
          [Q("How do I get it after paying?", "The download link appears right after checkout and is emailed to you. It's a ZIP with all PDFs."),
           Q("Can I print at a copy shop?", "Yes, for your own personal use."),
           Q("Do I need special software?", "No. Any PDF reader prints it; for the tablet edition use a note app that supports links.")],
          ["3 formats", "Instant download", "~4 MB ZIP"], ["printable-planner-2027", "digital-planner-2027-goodnotes", "weekly-planner-2027"]),
        P("yearly-planner-2027", "2027 yearly planner", "2027 Yearly Planner & Year at a Glance · One-Page 2027 Calendar (PDF)",
          "2027 yearly planner: one-page 2027 calendar, year-at-a-glance grid for birthdays and trips, yearly goals and money overview. Monthly and weekly pages included.",
          "2027 yearly planner and year at a glance",
          "See the whole of 2027 on one page, then plan the big dates on the year-at-a-glance grid before you fill in any month.",
          ["yearly", "goals", "bills"],
          f"""<h2>2027 at a glance: the facts</h2><ul><li>Starts on Friday, Jan 1; ends on Friday, Dec 31</li><li>365 days (not a leap year), {total_wd} weekdays, {total_wk} workdays after US federal holidays</li><li>Easter: Sunday, March 28 · Daylight saving time starts March 14 and ends November 7 (US)</li><li>ISO week 1 starts Monday, Jan 4 (Jan 1–3 belong to ISO week 53 of 2026). The planner numbers weeks from Dec 28, 2026, so its “Week 2” is ISO week 1.</li></ul>
<h2>Fill in the year in 20 minutes</h2><ol><li>Birthdays and anniversaries on the year-at-a-glance grid.</li><li>Fixed dates: renewals, taxes, school breaks, trips.</li><li>Three goals for the year on the goals page.</li><li>Savings goal on the finances page.</li></ol>
<h2>Workdays per month</h2>{tm}""",
          [Q("Is the yearly calendar a separate printable?", "It's page 4 of the planner; you can print only that page."),
           Q("Is there a year-at-a-glance page?", "Yes: 12 columns × 31 rows to note birthdays, trips and due dates."),
           Q("Is 2027 a leap year?", "No. The next leap year is 2028.")],
          ["One-page calendar", "Year at a glance", "Goals + money"], ["monthly-planner-2027", "goal-planner-2027", "us-holidays-planner-2027"]),
    ]


def construir(B):
    hechos = []
    pags = paginas()
    by = {p["slug"]: p for p in pags}
    U = B.I.UI["en"]
    Pk = B.P[K]
    comprar = U["buy_price"].format(p=Pk["precio"])
    for p in pags:
        path = f"{HUB}{p['slug']}/"
        p["_path"] = path
    for p in pags:
        path = p["_path"]
        pag = "t50-" + p["slug"][:32]
        alt = {"en": path}
        ld_p = B.product_ld(K, p["desc"])
        ld_p["name"] = p["h1"][:1].upper() + p["h1"][1:]
        ld_p["offers"]["url"] = B.SITE + path
        schemas = [ld_p, B.faq_ld(p["faq"]), B.crumbs_ld([(B.MARCA, "/en/"), ("2027 planners", HUB), (p["h1"], path)])]
        h = B.head("en", p["title"], p["desc"], path, Pk["og"], Pk["tema"], schemas, alt, og_type="product")
        h += B.header("en", alt, None, pag)
        rel = "".join(f'<a class="card rv d{i % 3}" href="{by[r]["_path"]}" style="text-decoration:none;color:inherit"><h3>{E(by[r]["h1"])}</h3><p>{E(by[r]["desc"])}</p></a>' for i, r in enumerate(p["rel"]))
        fu = "".join(f'<li><a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(t)}</a></li>' for t, u in p["fuentes"])
        h += f"""<main>
<section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap">
<div><div class="crumbs"><a href="/en/">{U['home_name']}</a> › <a href="{HUB}">2027 planners</a></div><div class="pill">{E(Pk['tag'])}</div><h1>{E(p['h1'][:1].upper() + p['h1'][1:])}</h1><p class="lead">{E(p['lead'])}</p>
<ul class="chips">{''.join(f'<li>{E(c)}</li>' for c in p['chips'])}</ul>
<div class="cta-row">{B.btn(K, pag + '-hero', comprar)}<div class="price">{B.precio_html(K)}<small>{U['pago']}</small><small class="garantia">✓ {U['garantia']}</small></div></div></div>
<div class="hero-shot"><img src="/img/{Pk['img']}.webp" alt="{E(p['h1'])} preview" width="960" height="540" fetchpriority="high"></div>
</div></section>
<section class="alt"><div class="wrap"><div class="kicker rv">Preview</div><h2 class="rv">Real pages from the PDF</h2>{prev([(f, ALT[f]) for f in p['imgs']])}</div></section>
<section><div class="wrap"><article class="art">{p['cuerpo']}
<aside class="promo"><img src="/img/{Pk['img']}.webp" alt="{E(Pk['nombre'])}" width="960" height="540" loading="lazy">
<div><h3>{E(Pk['nombre'])}</h3><p>{E(Pk['resumen'])}</p>{B.btn(K, pag + '-medio', None, 'btn')}</div></aside>
<h2>{U['k_faq']}</h2><div class="faq">{B.faq_html(p['faq'])}</div>
{f'<h2>Sources</h2><ul class="src">{fu}</ul>' if fu else ''}
</article></div></section>
<section class="alt"><div class="wrap"><div class="center"><div class="kicker">Related 2027 planners</div></div><div class="grid">{rel}</div>
<p class="center" style="margin-top:20px"><a class="btn ghost" href="{HUB}">All 2027 planners →</a></p></div></section>
<section><div class="wrap"><div class="final rv"><span class="blob a"></span><h2>Get your 2027 planner today</h2><p>One payment, instant download, print or use on your tablet.</p>{B.btn(K, pag + '-final', comprar)}</div></div></section>
</main>"""
        h += B.footer("en", B.sticky(K, pag, "2027 Planner PDF"))
        B.URLS.append((path, "0.8", alt))
        hechos.append(B.write(path, h))
    # hub = product page
    alt = {"en": HUB}
    desc = "2027 planners in English: printable (US Letter, A4) and digital (GoodNotes) PDF with yearly, monthly and weekly pages. Pick the planner for your use: teachers, students, moms, small business, goals or budget."
    faq = [("What's the difference between these planners?", "<p>They're the same 102-page 2027 planner; each page explains how to use it for one purpose. You buy it once and get everything.</p>"),
           ("What formats are included?", "<p>US Letter, A4 and a hyperlinked tablet PDF, each in a US-holidays edition and a blank edition.</p>"),
           ("Is there a refund?", f"<p>{E(U['garantia'])}.</p>")]
    ld_p = B.product_ld(K, desc)
    schemas = [ld_p, B.faq_ld(faq), B.crumbs_ld([(B.MARCA, "/en/"), ("2027 planners", HUB)]),
               {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": B.SITE + p["_path"], "name": p["h1"]} for i, p in enumerate(pags)]}]
    h = B.head("en", "2027 Planners (Printable & Digital PDF) · Weekly, Monthly, Teacher, Student, Budget", desc, HUB, Pk["og"], Pk["tema"], schemas, alt, og_type="product")
    h += B.header("en", alt, None, "t50-hub")
    cards = "".join(f'<a class="card rv d{i % 3}" href="{p["_path"]}" style="text-decoration:none;color:inherit"><div class="ico">🗓️</div><h3>{E(p["h1"][:1].upper() + p["h1"][1:])}</h3><p>{E(p["desc"])}</p></a>' for i, p in enumerate(pags))
    h += f"""<main>
<section class="hero"><span class="blob a"></span><span class="blob b"></span><div class="wrap">
<div><div class="crumbs"><a href="/en/">{U['home_name']}</a> › 2027 planners</div><div class="pill">{E(Pk['tag'])}</div><h1>2027 planners: printable and digital</h1>
<p class="lead">{E(Pk['resumen'])}</p><ul class="chips"><li>US Letter + A4</li><li>GoodNotes-ready</li><li>53 weeks, Monday start</li><li>US holidays or blank</li></ul>
<div class="cta-row">{B.btn(K, 't50-hub-hero', comprar)}<div class="price">{B.precio_html(K)}<small>{U['pago']}</small><small class="garantia">✓ {U['garantia']}</small></div></div></div>
<div class="hero-shot"><img src="/img/{Pk['img']}.webp" alt="2027 planner PDF preview" width="960" height="540" fetchpriority="high"></div></div></section>
<section class="alt"><div class="wrap"><div class="kicker rv">Preview</div><h2 class="rv">What's inside</h2>{prev([(f, ALT[f]) for f in ['yearly', 'monthly', 'weekly', 'habits', 'budget', 'holidays']])}
<div class="art" style="margin-top:24px">{INC}</div></div></section>
<section><div class="wrap"><div class="center"><h2 class="rv">Find the 2027 planner for you</h2><p class="sub rv">Same planner, explained for each use.</p></div><div class="grid">{cards}</div></div></section>
<section class="alt"><div class="wrap"><div class="center"><div class="kicker rv">{U['k_faq']}</div></div><div class="faq">{B.faq_html(faq)}</div>
<p class="center" style="margin-top:20px">Guides: <a href="/en/2027-planner-by-use/">2027 planner by use</a> · <a href="/en/tools/printable-calendar-2027/">free printable 2027 calendar</a></p></div></section>
<section><div class="wrap"><div class="final rv"><span class="blob a"></span><h2>Plan all of 2027 in one PDF</h2><p>One payment of USD {Pk['precio']}, instant download.</p>{B.btn(K, 't50-hub-final', comprar)}</div></div></section>
</main>"""
    h += B.footer("en", B.sticky(K, "t50-hub", "2027 Planner PDF"))
    B.URLS.append((HUB, "0.9", alt))
    hechos.append(B.write(HUB, h))
    return hechos
