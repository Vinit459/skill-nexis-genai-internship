# Week 4 Notes - APIs & Automation

## API kya hai?
- API ek waiter jaisa hai: hum order (request) dete hain, kitchen (server) se khana (data) laakar deta hai.
- Data aksar JSON format me aata hai, jo Python dictionary jaisa dikhta hai.
- GET matlab data maangna, POST matlab data bhejna.
- Status code: 200 = OK, 404 = nahi mila, 500 = server ki galti.

## requests library
- Install: pip install requests
- requests.get(url) se data maango
- response.json() se data ko dictionary/list me badlo
- timeout=10 lagana achhi aadat hai, warna program atka reh sakta hai
- Internet na ho to error aata hai, isliye try-except lagaya

## Free APIs jo use ki
- JSONPlaceholder (jsonplaceholder.typicode.com) - practice ke liye fake users/posts
- Open-Meteo (open-meteo.com) - bina API key ke weather
- Kuch APIs me API key lagti hai, wo password jaisi hoti hai, GitHub par kabhi mat dalo

## Automation
- os.listdir() = folder ki files ki list
- os.path.splitext() = file ka extension alag karna (.jpg, .pdf)
- shutil.move() = file ko dusre folder me bhejna
- datetime.now() = aaj ki date/time
- Pehle dry-run karo (sirf print), pakka ho jaye tab asli move karo

## Galtiyon se seekha
- API ka data hamesha waisa nahi hota jaisa socha tha, pehle print karke dekho
- Key galat likho to KeyError aata hai, .get() use karna safe hai
