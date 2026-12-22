# Python Week 4 - APIs & Automation

Skill Nexis Python Programming Internship ka Week 4 assignment.
Is week me maine seekha ki Python se internet ki API se data kaise lete hain
aur roz ke chhote kaam automate kaise karte hain.

## Files

- `api_basics.py` - API se GET request bhejkar JSON data lena (JSONPlaceholder free API)
- `weather_app.py` - Open-Meteo free API se bina API key ke weather check karna
- `automation_tasks.py` - Files ko extension ke hisaab se organise karne wala automation (dry-run)
- `mini_project.py` - API se posts laakar file me save karne wala chhota project
- `notes.md` - Week 4 ke mere notes

## Kaise chalaye

    pip install requests
    python api_basics.py
    python weather_app.py
    python automation_tasks.py
    python mini_project.py

API wale programs ke liye internet chahiye. Internet na ho to program
error message dikhayega, crash nahi hoga (try-except use kiya hai).

## Kya seekha

- API = dusre program se data maangne ka tareeka
- requests.get(url) se data aata hai, .json() se dictionary/list ban jata hai
- Status code 200 matlab sab theek hai
- Automation me os, shutil aur datetime modules kaam aate hain
- Pehle dry-run (sirf print) karna safe rehta hai
