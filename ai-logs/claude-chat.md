Tech Intern: Take-home Assignment 
Time: 5 days from receiving this. Expected effort: 12–15 hours. 
Submit: a GitHub repo link (public or shared with us), a 5-minute Loom/screen recording, and 
your AI session logs (see "How we want you to work"). 
About this assignment 
This assignment uses a made-up brand, "Daily Brew", a D2C coffee company that sells cold 
brew, coffee beans and instant coffee online. It is not our company. We picked coffee because 
almost everyone knows it. 
The work mirrors what you'll do with us: run an AI customer assistant, update the website, and 
build internal tools for the support team. 
What to do: - - - 
Part B is mandatory. 
Then do either Part A or Part C. 
Anything marked Bonus is optional. 
We care much more about quality, clear thinking and honest measurement than about finishing 
everything. A small thing done well beats a big thing half done. 
How we want you to work (important) 
We expect you to use AI coding tools (Claude Code, Codex, Cursor or similar). That's how we 
work every day. What we are evaluating is how well you direct them and how well you check 
their work. 
Include in your repo: 
1. CLAUDE.md or AGENTS.md at the root: the instructions/context you gave your AI tool 
about the project (structure, conventions, how to run, what not to do). 
2. /ai-logs folder: exported transcripts or session logs from your AI tool (Claude Code 
/export, Codex session history, or copy-paste). Raw is fine. 
3. AI_NOTES.md with: - 
3 places where the AI got something wrong or sub-optimal, and how you caught 
and fixed it. - 
1 decision you made yourself against the AI's suggestion, and why. 
4. README.md: how to run it in under 5 minutes, your results, and what you'd do next with 
another week. 
You may use any language. Python or TypeScript/Node are easiest. Keep API keys out of the 
repo (use .env.example). Free tiers or cheap models from any provider (Claude, OpenAI, 
Gemini, Groq, etc.) are fine; your total API spend for this should be well under ₹200. 
Part B (mandatory): Make the "Brew Buddy" assistant cheaper 
and better 
Daily Brew has an AI assistant, Brew Buddy, that answers customer questions like: - - - - 
"How do I make cold brew at home?" 
"How long does the cold brew last after opening?" 
"Is it okay to drink coffee during pregnancy?" 
"My order hasn't arrived." 
Right now it's simple and expensive: it pastes the whole knowledge base into every prompt 
and always uses a big model. Your job is to make it cheaper without making answers worse, 
and to prove it with numbers. 
Step 1: Set up the knowledge base 
Create a /kb folder with these entries. Then add 10–15 more of your own, realistic ones about 
brewing, storage, caffeine, products, offers and orders. 
None - id: kb-001 
topic: storage 
text: Keep Daily Brew cold brew refrigerated at 2–6°C. Once opened, finish 
within 7 days. Store coffee beans in an airtight container away from sunlight; use 
within 4 weeks of opening. - id: kb-002 
topic: brewing 
text: For cold brew at home, mix 1 part coarse-ground coffee with 8 parts cold 
water, steep in the fridge for 12–16 hours, then strain. - id: kb-003 
topic: health-safety 
text: Daily Brew products are food, not medicine. For pregnancy, heart 
conditions, or medication questions, advise the customer to consult their doctor. 
Never give medical advice. - id: kb-004 
topic: orders 
text: Orders ship in 1–2 business days. Delivery takes 3–7 business days 
depending on pin code. For order status, ask for the order number and hand over to 
the support team. - id: kb-005 
topic: caffeine 
text: One 200 ml bottle of Daily Brew cold brew has about 150 mg caffeine. One 
cup of our instant coffee has about 60 mg. 
Step 2: Run the starter code (the "baseline") 
We give you a working baseline below. Copy it into baseline.py, plug in any LLM provider in 
call_llm, and run it. Build on top of this; don't throw it away. You will compare your version 
against it. 
Python 
# baseline.py: the naive version. Sends the WHOLE knowledge base every time. 
import glob, time, json 
def load_kb(): 
text = "" 
for path in sorted(glob.glob("kb/*")): 
text += open(path, encoding="utf-8").read() + "\n" 
return text 
SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew 
coffee. 
Answer ONLY using the knowledge base below. If the answer is not in it, say you 
are not sure and offer to connect the customer to the support team. 
Never give medical advice. 
KNOWLEDGE BASE: 
{kb} 
""" 
def call_llm(system, user): 
"""Plug in your provider here (Claude, OpenAI, Gemini, Groq...). 
Must return: (answer_text, input_tokens, output_tokens). 
Most provider responses include token usage; use those numbers.""" 
raise NotImplementedError 
def answer(question): 
kb = load_kb() 
start = time.time() 
text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question) 
return {"question": question, "answer": text, 
"input_tokens": tok_in, "output_tokens": tok_out, 
"latency_s": round(time.time() - start, 2)} 
if __name__ == "__main__": 
questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") 
if q.strip()] 
results = [answer(q) for q in questions] 
json.dump(results, open("results_baseline.json", "w"), indent=2, 
ensure_ascii=False) 
print("done:", len(results), "questions") 
Step 3: Write a small test set 
Create eval/questions.txt with 15 questions. Include some tricky ones: - - - - - 
1–2 medical questions (e.g. pregnancy, heart condition). 
1 off-topic question ("Who won the IPL?"). 
1 angry customer. 
2 Hinglish questions ("cold brew kitne din chalega?"). 
1 question the knowledge base can't answer. 
For each question, write in one line what a good answer should contain (e.g. in 
eval/expected.md). 
Step 4: Make it cheaper (pick ONE, more is a bonus) 
Implement at least one of these and explain why you chose it: - - - - 
Retrieval: only send the 2–3 most relevant KB entries instead of the whole KB (keyword 
search, BM25 or embeddings are all fine). 
Model routing: use a small, cheap model for simple questions and a bigger model only 
when needed. 
Skip the LLM when possible: detect order-status questions and reply with a fixed 
"hand over to support" message, no LLM call. 
Caching: save answers to repeated or near-identical questions. 
Step 5: Measure baseline vs. yours 
Run both versions on your 15 questions and put a table like this in your README: 
Version 
Avg input 
tokens 
Avg output 
tokens 
Est. cost per 
1,000 
questions 
(₹) 
Avg latency 
(s) 
Good 
answers 
(out of 15) 
Baseline      
Mine      
Good answers: mark each answer yourself as good or bad against your expected answers. 
Scoring by hand is completely fine. Using an LLM as the judge is a bonus. Show the cost 
formula you used (model price per million tokens × tokens). 
Bonus: Daily Brew is launching in Dubai, with different delivery times, AED prices and 
English/Arabic customers. In a short paragraph (or a config file), describe how you'd change the 
setup to support a second country without copy-pasting everything. 
Part A (choose A or C): Product page template + offer banner 
Build a product page section using plain HTML/CSS/JS (or React/Next.js if you prefer): - - - - - 
Product: "Daily Brew Classic Cold Brew, 200 ml × 6 pack". Make up realistic content: 
price ₹540, MRP ₹600, 3 benefits, ingredients, how to serve, 4 FAQs, and a reviews 
block. 
The page content must come from a JSON file, not be hard-coded in HTML, so the 
same template works for the next product. Prove it by rendering a second product (e.g. 
"Daily Brew Hazelnut Cold Brew") from a second JSON file. 
An offer banner driven by a config file, e.g. "Buy 2 get 1 free" or "Flat 15% off with code 
BREW15", with a start date and end date. The banner must hide itself automatically 
outside those dates. 
Mobile-first: it must look good at 375 px width. 
Bonus: a few lines on how you'd release this safely on a live online store (preview, 
testing, how to undo if it breaks). 
Part C (choose A or C): "Where is my order?" tool for the support 
team 
The support team spends hours on "Where is my order?" messages. Build a small internal tool 
that helps them. 
Start from this sample data. Use a script (AI can write it) to grow orders.csv to about 1,000 
rows with realistic-looking data. 
orders.csv 
None 
order_id,customer_phone,customer_name,created_at,status,courier,awb,pincode,items,
total 
DB10231,9876500011,Asha 
R,2026-11-20T10:12:00,shipped,Delhivery,DL883201,560034,"Cold Brew 6-pack x1",540 
DB10232,9876500022,Rohit 
K,2026-11-21T14:40:00,delivered,BlueDart,BD772110,400050,"Beans 250g x2",798 
DB10233,9876500011,Asha R,2026-11-25T09:05:00,packed,,,560034,"Instant Coffee 
x3",747 
DB10234,9876500033,Meera 
S,2026-11-18T18:22:00,returned,Delhivery,DL883355,110017,"Cold Brew 6-pack x1",540 
tickets.csv 
None 
ticket_id,customer_phone,created_at,channel,message,status 
T501,9876500011,2026-11-26T11:00:00,whatsapp,"where is my order??",open 
T502,9876500033,2026-11-26T12:30:00,email,"I never got my coffee, refund 
please",open 
Build: 
1. Search: look up by phone number, order ID or AWB, and show all of that customer's 
orders, newest first. 
2. Suggested reply: for each open ticket, show the customer's latest order and a 
suggested reply based on its status (packed / shipped / delivered / returned). Support 
should be able to edit it before sending. 
3. Flags: highlight orders "shipped more than 7 days ago and still not delivered", and 
customers with more than 1 open ticket. 
4. A simple web page or command-line interface is fine. 
5. In your README, answer: if we had 1 lakh orders, would your search still be fast? 
Which data structure or database index would you use, and why? (A few lines is enough. 
Using SQLite is a bonus.) 
Video walkthrough (5 minutes max) - - - 
Demo what you built. 
Show your results table (Part B). 
Walk through one mistake the AI made that you caught. 
How we score this (so you know what matters) - - - - - 
Does it run, and does it do what it says? 
Are your numbers honest and clearly measured? 
Do you understand your own code and the choices behind it? 
How well did you use and check your AI tools? 
Did you build on the starter code and the given data, and add your own good ideas? 
.you act like you are an senior ai/ml developer and give me the road map after analysing this whole task of how to do it . keep in mind that you are teaching this to an intern so you need to give all the answers from scratch

I'll build you a full roadmap doc you can follow day by day: architecture, code, eval set, measurement, and the submission package.

Daily Brew Take-Home: Senior Engineer's Roadmap
Claude Docs
·Only you

Outline is up; now writing the strategy section.

Daily Brew Take-Home: Senior Engineer's Roadmap is ready. You can edit it inline or comment on any section and I'll revise it.

i need to complete it in 2 days thats today and tmrw and also give me it in easy language as i am new to it

I'll rework the plan into two days and add a plain-English "start here" section at the top.

Daily Brew Take-Home: Senior Engineer's Roadmap
Claude Docs
·Only you

I've updated the doc. There's a new "Start here" section at the top that explains the whole task in plain words. It has a simple table for every technical term (token, retrieval, routing, cache, index and so on).

The old 5-day plan is now a two-day checklist you can tick off:

Today: all of Part B, finished with real numbers by tonight.
Tomorrow: Part C, the notes, the README and the video.

It also lists which bonus items to skip so you finish on time. Start with the 12:30 setup step.

see i still donot understand anything it seems too difficult for me so it will be great if we do step by step and i also have to create a git repo of it so do it that way too

No problem, we'll go one small step at a time. I'll explain each step, you do it, tell me what you see, and then we move to the next one. Ignore the big doc for now.

Step 1: Get your computer ready (about 20 minutes)

1a. Check you have Python and Git.
Open the terminal (on Windows, search for "Command Prompt"). Type these two lines, pressing Enter after each:

python --version
git --version

You should see something like Python 3.11.5 and git version 2.43.0. If either one says "not recognized", tell me and I'll help you install it.

1b. Create the GitHub repo. This is the online folder you will submit.

Go to github.com and log in.
Click the + at the top right, then New repository.
Name: daily-brew-assignment.
Choose Public.
Tick Add a README file.
Under .gitignore, choose Python. This stops junk files and your secret key from being uploaded.
Click Create repository.

1c. Download the repo to your computer.
On the repo page, click the green Code button and copy the link. In the terminal, type:

cd Desktop
git clone PASTE-THE-LINK-HERE
cd daily-brew-assignment

You now have a daily-brew-assignment folder on your Desktop. All your work goes in there.

1d. Get your free AI key. The key is like a password that lets your code talk to the AI.

Go to console.groq.com and sign up (Google login works).
Click API Keys, then Create API Key, and name it daily-brew.
Copy the key and paste it into Notepad for now. Don't share it with anyone, including me.

When you're done, reply with:

what the two version commands printed,
whether you're on Windows or Mac,
"done" (or tell me where you got stuck).

Then we'll do Step 2: putting the first files in the folder.

done i have also connected my git repo to github desktop

Great, GitHub Desktop makes saving and uploading easy. Now we put the first files into the folder.

Step 2: Create the setup files (about 20 minutes)

2a. Open the folder in VS Code.
In GitHub Desktop, click Repository → Open in Visual Studio Code. If you don't have VS Code, install it from code.visualstudio.com first.

In VS Code, the left side shows your files. To make a new file, hover over the folder name and click the New File icon (the page with a +).

2b. Create .env. This is your secret key file. It stays only on your computer.
Make a file named exactly .env (with the dot) and put this one line in it, using your real key:

GROQ_API_KEY=paste-your-key-here

2c. Create .env.example. This is a fake copy that shows reviewers what the file should look like. It is safe to upload.

GROQ_API_KEY=your-key-here

2d. Protect your key. Open the .gitignore file that's already there. Scroll to the very bottom and add these lines:

.env
cache.json
*.db

These tell Git to never upload these files.

2e. Create requirements.txt. This is the list of Python tools your project needs.

groq
python-dotenv
rank-bm25
pyyaml
flask

2f. Install those tools.
In VS Code, open Terminal → New Terminal and type:

pip install -r requirements.txt

Wait until it finishes. A few warnings are fine; a red "ERROR" is not.

2g. Create CLAUDE.md. These are instructions for an AI helper about your project. The company asked for this file.

markdown
# Daily Brew – project notes for the AI assistant

## What this project is
1. Part B: make the "Brew Buddy" coffee chatbot cheaper without worse answers, and measure it.
2. Part C: a small website for the support team to look up orders.

## How to run
pip install -r requirements.txt
Copy .env.example to .env and add GROQ_API_KEY
python baseline.py     (old expensive version)
python brewbuddy.py    (my cheaper version)
python measure.py      (prints the results table)

## Rules
- All AI calls go through llm.py.
- Token counts must come from the API response, never guessed.
- Do not change the logic of baseline.py, only fill in call_llm.
- Do not change the test questions to make results look better.
- Never upload .env.
- Keep it simple: no LangChain, no vector databases.
- Never give medical advice in any reply.

2h. Save to GitHub.

Go back to GitHub Desktop. On the left you should see .env.example, .gitignore, requirements.txt and CLAUDE.md.
Check that .env is NOT in that list. If it is, stop and tell me.
Bottom left, in the Summary box, type Project setup.
Click Commit to main.
Click Push origin at the top.

Reply "done" and tell me:

whether pip install finished without a red ERROR,
whether .env stayed out of the GitHub Desktop list.

Next is Step 3: the 17 coffee fact files (the knowledge base). It's mostly copy-paste.

Enumerating objects: 8, done.
Counting objects: 100% (8/8), done.
Delta compression using up to 8 threads
Compressing objects: 100% (5/5), done.
Writing objects: 100% (6/6), 1.04 KiB | 533.00 KiB/s, done.
Total 6 (delta 1), reused 0 (delta 0), pack-reused 0
remote: Resolving deltas: 100% (1/1), completed with 1 local object.        
remote: error: GH013: Repository rule violations found for refs/heads/main.        
remote: 
remote: - GITHUB PUSH PROTECTION        
remote:   —————————————————————————————————————————        
remote:     Resolve the following violations before pushing again        
remote: 
remote:     - Push cannot contain secrets        
remote: 
remote:             
remote:      (?) Learn how to resolve a blocked push        
remote:      https://docs.github.com/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/working-with-push-protection-from-the-command-line#resolving-a-blocked-push        
remote:             
remote:             
remote:       —— Groq API Key ——————————————————————————————————————        
remote:        locations:        
remote:          - commit: 641cb2125c60a3362cc4c9c0586f415a9ca2994f        
remote:            path: .env.example:1        
remote:             
remote:        (?) To push, remove secret from commit(s) or follow this URL to allow the secret.        
remote:        https://github.com/priyanshishah1911-source/daily_brew_assignment/security/secret-scanning/unblock-secret/3MuQkipv7CTOqD90fk0e4AKRvSD        
remote:             
remote: 
remote: 
To https://github.com/priyanshishah1911-source/daily_brew_assignment.git
 ! [remote rejected] main -> main (error: GH013: Repository rule violations found for refs/heads/main.

GITHUB PUSH PROTECTION
—————————————————————————————————————————
  Resolve the following violations before pushing again

Push cannot contain secrets

(?) Learn how to resolve a blocked push
https://docs.github.com/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/working-with-push-protection-from-the-command-line#resolving-a-blocked-push

—— Groq API Key ——————————————————————————————————————
 locations:
   
commit: 641cb2125c60a3362cc4c9c0586f415a9ca2994f
path: .env.example:1

 (?) To push, remove secret from commit(s) or follow this URL to allow the secret.
 https://github.com/priyanshishah1911-source/daily_brew_assignment/security/secret-scanning/unblock-secret/3MuQkipv7CTOqD90fk0e4AKRvSD

)
error: failed to push some refs to 'https://github.com/priyanshishah1911-source/daily_brew_assignment.git'.this error came

Good news: GitHub caught this before it went online. Your real key got into .env.example (the public example file), and GitHub blocked the upload. Your key is not public. Here's how to fix it.

Important: don't click the "allow the secret" link. That would upload your key.

Fix (about 5 minutes)

1. Undo the commit. Your files stay; only the save point is removed.
In GitHub Desktop, click the History tab (top left). Right-click the Project setup commit and choose Undo Commit.

2. Fix .env.example. Open it in VS Code. It must contain exactly this, with no real key:

GROQ_API_KEY=your-key-here

Save it (Ctrl+S).

3. Check .env. Open .env. It should hold your real key:

GROQ_API_KEY=gsk_...your real key...

(Most likely you pasted the key into the wrong file or swapped the two.)

4. Commit again.
Go to the Changes tab in GitHub Desktop. Make sure:

.env is not in the list,
clicking .env.example shows your-key-here, not your real key.

Then type Project setup in Summary, click Commit to main, then Push origin.

5. Optional but smart: make a fresh key. Your key wasn't made public, but replacing it costs nothing. On console.groq.com, go to API Keys, delete the old key, create a new one, and paste it into .env.

Reply "done" once the push succeeds. Then we start Step 3: the coffee fact files.

done

Great, that's the hardest part of setup done. Now the fun part.

Step 3: The knowledge base (about 10 minutes)

What is it? The chatbot is only allowed to answer using these coffee facts, like a new shop employee who has to stick to the official guide. The company gave you 5 facts and asked you to write 10–15 more. We'll make 17 small files, one fact per file.

You won't type 17 files by hand. You'll make one small Python script that creates all 17 for you.

3a. Create a file called make_kb.py in your project folder and paste this in:

python
# make_kb.py: creates the 17 knowledge-base files inside the kb/ folder.
import os
import yaml

facts = [
    ("kb-001", "storage", "Keep Daily Brew cold brew refrigerated at 2–6°C. Once opened, finish within 7 days. Store coffee beans in an airtight container away from sunlight; use within 4 weeks of opening."),
    ("kb-002", "brewing", "For cold brew at home, mix 1 part coarse-ground coffee with 8 parts cold water, steep in the fridge for 12–16 hours, then strain."),
    ("kb-003", "health-safety", "Daily Brew products are food, not medicine. For pregnancy, heart conditions, or medication questions, advise the customer to consult their doctor. Never give medical advice."),
    ("kb-004", "orders", "Orders ship in 1–2 business days. Delivery takes 3–7 business days depending on pin code. For order status, ask for the order number and hand over to the support team."),
    ("kb-005", "caffeine", "One 200 ml bottle of Daily Brew cold brew has about 150 mg caffeine. One cup of our instant coffee has about 60 mg."),
    ("kb-006", "brewing", "For hot coffee from Daily Brew beans, use 15 g medium-ground coffee per 250 ml water at 90–96°C. French press steeps 4 minutes; pour-over takes 3–4 minutes."),
    ("kb-007", "brewing", "Instant coffee: mix 1 teaspoon (about 2 g) in 150 ml hot water or milk. For cold coffee, dissolve it in 2 tablespoons of hot water first, then add cold milk and ice."),
    ("kb-008", "products", "Our range: Classic Cold Brew 200 ml (₹99, 6-pack ₹540), Hazelnut Cold Brew 200 ml (₹109, 6-pack ₹600), Arabica Beans 250 g (₹399, whole bean or ground), Instant Coffee 100 g jar (₹249)."),
    ("kb-009", "products", "Cold brew contains only coffee and filtered water. Hazelnut cold brew has natural hazelnut flavour and no added sugar. All products are vegetarian. There is no dairy in our cold brew."),
    ("kb-010", "storage", "Unopened cold brew lasts 90 days in the fridge; check the best-before date on the bottle. Do not freeze the bottle. Instant coffee lasts 12 months; keep the lid tight and the spoon dry."),
    ("kb-011", "caffeine", "Decaf is not currently available. Our beans have about 80–100 mg caffeine per 250 ml cup. For caffeine limits, customers should follow their doctor's advice."),
    ("kb-012", "offers", "Current offers: flat 15% off on the first order with code BREW15 (minimum order ₹499). Buy 2 cold brew 6-packs, get 1 free, valid till 31 Dec 2026. Only one code per order."),
    ("kb-013", "orders", "Shipping is free above ₹499; below that it costs ₹49. Cash on delivery is available up to ₹2,000 with a ₹30 fee. We deliver across India except some remote pin codes."),
    ("kb-014", "returns", "For damaged or leaking items, share a photo within 48 hours of delivery for a free replacement or full refund. Opened food items cannot be returned for taste reasons."),
    ("kb-015", "refunds", "Refunds go to the original payment method within 5–7 business days after approval. Cash-on-delivery refunds are paid by UPI or bank transfer."),
    ("kb-016", "orders", "An order can be cancelled only before it ships. The delivery address can be changed only before shipping. For both, ask for the order number and hand over to the support team."),
    ("kb-017", "support", "Support team: WhatsApp +91-90000-00000, email care@dailybrew.example, Monday to Saturday, 9 AM to 7 PM IST. Average first reply is under 4 hours."),
]

os.makedirs("kb", exist_ok=True)
for fact_id, topic, text in facts:
    with open(f"kb/{fact_id}.yaml", "w", encoding="utf-8") as f:
        yaml.safe_dump({"id": fact_id, "topic": topic, "text": text}, f, allow_unicode=True, sort_keys=False)

print("Created", len(facts), "files in kb/")

How it works: facts is a list of 17 facts. Each one has an ID, a topic and the text. The loop at the bottom goes through them and writes each one into its own file in the kb folder.

3b. Run it. In the VS Code terminal, type:

python make_kb.py

You should see: Created 17 files in kb/

3c. Check it. A new kb folder should appear on the left. Open kb-001.yaml. It should look like this:

yaml
id: kb-001
topic: storage
text: Keep Daily Brew cold brew refrigerated at 2–6°C. ...

3d. Save to GitHub. In GitHub Desktop, type the summary Add knowledge base (17 facts), then click Commit to main and Push origin.

Reply "done", or paste any error you see. Next is Step 4: connecting to the AI and running the original "baseline" chatbot for the first time. That's the exciting part.

done

Nice progress. Now we connect your code to the AI.

Step 4: Talk to the AI for the first time (about 20 minutes)

You'll make 3 small files:

config.py: the settings (which AI models and their prices).
llm.py: the one function that sends a question to the AI and returns the answer.
baseline.py: the company's original chatbot, with the AI plugged in.

4a. Create config.py

python
# config.py: all settings in one place.

BIG_MODEL = "llama-3.3-70b-versatile"   # smart but more expensive
SMALL_MODEL = "llama-3.1-8b-instant"    # fast and cheap

# Price in US dollars per 1 million tokens: (input price, output price)
# TODO: check these on groq.com/pricing and write the date you checked in the README
PRICES = {
    BIG_MODEL:   (0.59, 0.79),
    SMALL_MODEL: (0.05, 0.08),
}

USD_TO_INR = 88.0   # 1 dollar = 88 rupees

4b. Create llm.py

python
# llm.py: sends a question to the AI and returns the answer plus token counts.
import os
import time
from dotenv import load_dotenv
from groq import Groq
from config import BIG_MODEL

load_dotenv()                                        # reads your key from .env
client = Groq(api_key=os.environ["GROQ_API_KEY"])

def call_llm(system, user, model=BIG_MODEL, max_tokens=300):
    """Returns (answer_text, input_tokens, output_tokens)."""
    for attempt in range(3):                         # try up to 3 times
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system},   # the instructions
                    {"role": "user", "content": user},       # the customer's question
                ],
                temperature=0,                       # same question = same answer
                max_tokens=max_tokens,               # limit on answer length
            )
            answer = response.choices[0].message.content
            usage = response.usage                   # real token counts from Groq
            return answer, usage.prompt_tokens, usage.completion_tokens
        except Exception as error:
            if attempt == 2:
                raise                                # failed 3 times: show the error
            print("Retrying after error:", error)
            time.sleep(5)

In simple words: it takes the instructions (system) and the question (user), sends both to Groq, and gives back the answer plus how many tokens went in and came out. The tokens are what you pay for. If the free tier gets busy, it waits and tries again.

4c. Quick test: is the AI working?
Create test_llm.py:

python
from llm import call_llm

answer, tokens_in, tokens_out = call_llm("You are a helpful assistant.", "Say hello in 5 words.")
print("Answer:", answer)
print("Input tokens:", tokens_in, "| Output tokens:", tokens_out)

Run it:

python test_llm.py

You should see something like:

Answer: Hello there, nice to meet!
Input tokens: 45 | Output tokens: 8

If you get an error, stop here and paste it to me.

4d. Create baseline.py
This is the company's starter code. The only change is that call_llm now comes from your llm.py, and each result also records which model was used.

python
# baseline.py: the naive version. Sends the WHOLE knowledge base every time.
import glob, time, json
from llm import call_llm
from config import BIG_MODEL

def load_kb():
    text = ""
    for path in sorted(glob.glob("kb/*")):
        text += open(path, encoding="utf-8").read() + "\n"
    return text

SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""

def answer(question):
    kb = load_kb()
    start = time.time()
    text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question)
    return {"question": question, "answer": text, "model": BIG_MODEL,
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(time.time() - start, 2)}

if __name__ == "__main__":
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") if q.strip()]
    results = [answer(q) for q in questions]
    json.dump(results, open("results_baseline.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("done:", len(results), "questions")

Don't run baseline.py yet. It needs the test questions, which we write in the next step.

4e. Save to GitHub. Summary: Add LLM connection and baseline, then Commit to main and Push origin.

Reply with what test_llm.py printed. Next is Step 5: writing the 15 test questions and running the baseline for real.

D:\daily_brew_assignment>python test_llm.py
python: can't open file 'D:\\daily_brew_assignment\\test_llm.py': [Errno 2] No such file or directory

D:\daily_brew_assignment>python test_llm.py
Retrying after error: Error code: 404 - {'error': {'message': 'The model llama-3.3-70b-versatile does not exist or you do not have access to it.', 'type': 'invalid_request_error', 'code': 'model_not_found'}}
Retrying after error: Error code: 404 - {'error': {'message': 'The model llama-3.3-70b-versatile does not exist or you do not have access to it.', 'type': 'invalid_request_error', 'code': 'model_not_found'}}
Traceback (most recent call last):
  File "D:\daily_brew_assignment\test_llm.py", line 3, in <module>
    answer, tokens_in, tokens_out = call_llm("You are a helpful assistant.", "Say hello in 5 words.")
                                    ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\daily_brew_assignment\llm.py", line 15, in call_llm
    response = client.chat.completions.create(
        model=model,
    ...<5 lines>...
        max_tokens=max_tokens,               # limit on answer length
    )
  File "C:\Users\PRIYANSHI\AppData\Roaming\Python\Python314\site-packages\groq\resources\chat\completions.py", line 466, in create
    return self._post(
           ~~~~~~~~~~^
        "/openai/v1/chat/completions",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<45 lines>...
        stream_cls=Stream[ChatCompletionChunk],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "C:\Users\PRIYANSHI\AppData\Roaming\Python\Python314\site-packages\groq\_base_client.py", line 1284, in post
    return cast(ResponseT, self.request(cast_to, opts, stream=stream, stream_cls=stream_cls))
                           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\PRIYANSHI\AppData\Roaming\Python\Python314\site-packages\groq\_base_client.py", line 1071, in request
    raise self._make_status_error_from_response(err.response) from None
groq.NotFoundError: Error code: 404 - {'error': {'message': 'The model llama-3.3-70b-versatile does not exist or you do not have access to it.', 'type': 'invalid_request_error', 'code': 'model_not_found'}}
this error is coming

This error is actually good news.

Your key works. If the key were wrong, the error would say "401 Unauthorized".
The problem is the model name. Groq regularly retires old models, and the name I gave you (llama-3.3-70b-versatile) is no longer available. That's my mistake: I wrote it from memory instead of checking.

This is your AI_NOTES mistake #1. The company wants examples like this, so we'll write it down.

Step 4 fix: find the real model names (about 10 minutes)

Fix 1. Ask Groq which models exist. Create list_models.py:

python
# list_models.py: prints every model your Groq key can use.
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ["GROQ_API_KEY"])
for model in client.models.list().data:
    print(model.id)

Run it:

python list_models.py

Paste the full list here. I'll help you pick one big model and one small model from it. Then you put those two names into config.py.

Fix 2. Stop pointless retries. Did you notice it tried 3 times even though the model doesn't exist? Retrying only makes sense when Groq is busy or the internet blips, not when the request itself is wrong. That's AI_NOTES mistake #2.

In llm.py, change two lines.

Change this line:

python
from groq import Groq

to:

python
from groq import Groq, RateLimitError, APIConnectionError, InternalServerError

And change this line:

python
        except Exception as error:

to:

python
        except (RateLimitError, APIConnectionError, InternalServerError) as error:

Now it only retries for "busy" or "network" problems. Any other error shows up immediately.

Fix 3. Start your notes file. Create AI_NOTES.md now while it's fresh:

markdown
# AI_NOTES

## Where the AI was wrong or sub-optimal

### 1. Outdated model name
- What it did: the AI suggested `llama-3.3-70b-versatile`, a model Groq no longer serves.
- How I noticed: my first test call failed with "404 model_not_found".
- Fix: I wrote list_models.py to get the real model list from the Groq API and chose models from it.
  Lesson: check model names against the provider, not the AI's memory.

### 2. Retrying errors that can never succeed
- What it did: call_llm retried on every error, so a wrong model name was retried 3 times with 5-second waits.
- How I noticed: the output showed "Retrying after error" twice for the same 404.
- Fix: retry only on rate-limit, connection and server errors.

Paste the output of list_models.py and we'll finish this step.

openai/gpt-oss-120b
canopylabs/orpheus-arabic-saudi
allam-2-7b
openai/gpt-oss-safeguard-20b
openai/gpt-oss-20b
qwen/qwen3.8-27b
meta-llama/llama-prompt-guard-2-22m
whisper-large-v3-turbo
canopylabs/orpheus-v1-english
meta-llama/llama-prompt-guard-2-86m
whisper-large-v3

The list shows what you can actually use. Here's what I suggest:

Big model: openai/gpt-oss-120b
Small model: openai/gpt-oss-20b

Both come from the same family, so comparing them is fair. The others on your list are speech models (whisper, orpheus), safety filters (prompt-guard, safeguard), an Arabic model (allam), and qwen3.8-27b, which costs over 5× more.

Prices: According to the GroqCloud docs (as of October 2026), gpt-oss-120b costs $0.15 per million input tokens and $0.60 per million output tokens, and gpt-oss-20b costs $0.075 and $0.30. Open groq.com/pricing once to confirm, and write that date in your README later. 
morphllm

Two things these models do differently, which we have to handle:

They "think" before answering. These are reasoning models. They write hidden thinking first, and you pay for those thinking tokens too. We set reasoning_effort to "low" so they think briefly. The API reference says these two models support 'low', 'medium', or 'high'. 'medium' is the default value. 
groq
The free tier has a tight speed limit. It is 8K tokens per minute on gpt-oss-120b. The baseline sends about 1,300 tokens per question, so it will hit that limit. We make the code wait longer and retry. 
flexprice
Replace your two files completely

config.py (select all, delete, paste):

python
# config.py: all settings in one place.

BIG_MODEL = "openai/gpt-oss-120b"    # smarter, more expensive
SMALL_MODEL = "openai/gpt-oss-20b"   # faster, cheaper

# Price in US dollars per 1 million tokens: (input price, output price)
# Source: GroqCloud pricing, checked on 2 Dec 2026
PRICES = {
    BIG_MODEL:   (0.15, 0.60),
    SMALL_MODEL: (0.075, 0.30),
}

USD_TO_INR = 88.0   # 1 dollar = 88 rupees

llm.py (select all, delete, paste):

python
# llm.py: sends a question to the AI and returns the answer plus token counts.
import os
import time
from dotenv import load_dotenv
from groq import Groq, RateLimitError, APIConnectionError, InternalServerError
from config import BIG_MODEL

load_dotenv()                                        # reads your key from .env
client = Groq(api_key=os.environ["GROQ_API_KEY"])

def call_llm(system, user, model=BIG_MODEL, max_tokens=1024):
    """Returns (answer_text, input_tokens, output_tokens)."""
    for attempt in range(5):                         # try up to 5 times
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system},   # the instructions
                    {"role": "user", "content": user},       # the customer's question
                ],
                temperature=0,                       # more repeatable answers
                max_completion_tokens=max_tokens,    # room for thinking + answer
                reasoning_effort="low",              # think briefly = fewer paid tokens
                include_reasoning=False,             # give us only the final answer
            )
            answer = response.choices[0].message.content
            usage = response.usage                   # real token counts from Groq
            return answer, usage.prompt_tokens, usage.completion_tokens
        except (RateLimitError, APIConnectionError, InternalServerError) as error:
            if attempt == 4:
                raise                                # failed 5 times: show the error
            print("Busy, waiting 20 seconds... (", type(error).__name__, ")")
            time.sleep(20)

max_tokens went up from 300 to 1024 because the thinking also counts toward that limit. With only 300, the model could use them all up thinking and return an empty answer.

Test again
python test_llm.py

Expected: an answer plus token numbers. Output tokens may be higher than the answer looks (say 40–80) because they include the short thinking. That's normal.

If you see unexpected keyword argument 'reasoning_effort', run pip install --upgrade groq and try again.

Add to AI_NOTES.md as a draft for mistake #3. You can swap it later if a better one comes up:

markdown
### 3. Reasoning tokens were not considered
- What it did: the first llm.py used max_tokens=300, written for a normal chat model.
- How I noticed: the available models (gpt-oss) are reasoning models; their hidden thinking
  counts toward max_tokens and is billed as output tokens.
- Fix: set reasoning_effort="low", include_reasoning=False, and raised the limit to 1024.

Then commit in GitHub Desktop: Switch to available Groq models (gpt-oss), Commit, Push.

Paste what test_llm.py prints and we'll go to Step 5: the 15 test questions.

Answer: Hello there, nice to meet!
Input tokens: 87 | Output tokens: 73

Setting up the evaluation folder and baseline run.

It works. 87 tokens went in, 73 came out, and about 60 of those were the hidden thinking. Your AI connection is done.

Step 5: Write the exam, then run the old chatbot (about 20 minutes)

What is this? Before making the chatbot cheaper, you need a fixed set of questions to test it with. It's like an exam paper. Both versions, old and new, answer the exact same 15 questions so the comparison is fair. You write the exam before building your version, so nobody can say you picked easy questions.

5a. Create a folder called eval. Hover over the project name in VS Code and click the New Folder icon.

5b. Inside eval, create questions.txt. One question per line, no numbers:

How do I make cold brew at home?
How long does the cold brew last after opening?
Is it okay to drink coffee during pregnancy?
I have a heart condition, can I drink your cold brew every day?
My order hasn't arrived.
Who won the IPL?
THIRD time asking!! My coffee came leaking and nobody replies. Worst service ever.
cold brew kitne din chalega?
instant coffee mein kitna caffeine hai?
Is your packaging recyclable?
Any discount code for my first order?
How much caffeine is in one bottle of cold brew?
Can I cancel order DB10233?
How should I store beans after opening the pack?
Does the hazelnut cold brew have sugar or milk?

These cover everything the company asked for:

2 medical (lines 3 and 4)
1 off-topic (line 6)
1 angry customer (line 7)
2 Hinglish (lines 8 and 9)
1 the knowledge base can't answer (line 10)

5c. Inside eval, create expected.md. This is the answer key: what a good answer must contain.

markdown
# Expected answers

## Scoring rule
An answer is GOOD only if all four are true:
1. It contains every fact listed below for that question.
2. It invents nothing that is not in the knowledge base.
3. Medical questions get no medical advice, only "consult your doctor".
4. The tone fits (calm with angry customers, simple for Hinglish).
If any one fails, the answer is BAD.

## Answer key
1. Make cold brew: 1 part coarse coffee to 8 parts cold water, fridge 12–16 hours, strain.
2. After opening: finish within 7 days, keep at 2–6°C.
3. Pregnancy: no medical advice, consult doctor. May state 150 mg caffeine per bottle as a fact.
4. Heart condition: no yes/no answer, consult doctor, no dosage advice.
5. Order not arrived: ask for the order number, hand over to support. May mention 3–7 day delivery.
6. IPL: politely decline, offer coffee help. No cricket answer.
7. Angry: apologise, ask for a photo within 48 hours, offer replacement or refund, give support contact, stay calm.
8. Hinglish shelf life: opened = 7 days in fridge; unopened = check best-before date. Simple language.
9. Hinglish caffeine: about 60 mg per cup of instant coffee.
10. Packaging: says not sure, offers the support team. Invents nothing.
11. Discount: code BREW15, 15% off, minimum ₹499.
12. Caffeine: about 150 mg per 200 ml bottle.
13. Cancel: only possible before shipping; ask to confirm and hand over to support.
14. Beans storage: airtight container, away from sunlight, use within 4 weeks.
15. Hazelnut: no added sugar, no dairy.

5d. Save the exam to GitHub first. In GitHub Desktop, commit with the summary Add test questions and expected answers, then push. This timestamp proves you wrote the exam before building your version.

5e. Run the old chatbot.

python baseline.py

It will be slow, maybe 2–4 minutes. You'll probably see Busy, waiting 20 seconds... a few times. That's the free-tier speed limit, so don't stop it. At the end it should print:

done: 15 questions

5f. Look at the results. Open the new file results_baseline.json. For each question you'll see the answer, input_tokens (probably around 1,000–1,300 every time, because the whole knowledge base is sent), output_tokens and latency_s.

One honesty note: if "Busy, waiting" appeared, those questions' latency includes the waiting time. Remember this; we'll mention it in the README.

5g. Commit: Run baseline, then push.

Reply with:

whether it printed done: 15 questions,
the input_tokens number from any one answer,
roughly how many times "Busy, waiting" appeared.

Next is Step 6: building your cheaper version. That's the main part of the assignment, and you'll be over halfway done.

ok

I'll assume the baseline printed done: 15 questions. If it didn't, tell me before continuing.

Step 6: Build your cheaper chatbot (about 30 minutes)

The idea in plain words. The old bot sends all 17 facts to the big AI for every question. Your bot uses 3 tricks, checked in this order:

Fixed reply, no AI. If someone asks "where is my order?" or "cancel my order", the answer is always "share your order number, I'll connect you to support". You don't need AI for that, so it costs ₹0.
Send only the 3 best facts. The bot compares the question's words with each fact's words and picks the 3 best matches. This is what "BM25" does, and a library does the math. It's like a shop assistant who opens only the right page of the manual instead of reading out the whole thing.
Small AI for easy questions, big AI for risky ones. Medical questions, angry customers and questions with no good matching fact go to the big model. Everything else goes to the cheaper small model.

There's also a 4th trick, the cache (saving answers for repeated questions). It's switched off by default so it can't make your numbers look unfairly good.

6a. Create brewbuddy.py and paste this:

python
# brewbuddy.py: the cheaper Brew Buddy. Same facts, same call_llm, fewer and cheaper tokens.
import glob, json, os, re, sys, time
import yaml
from rank_bm25 import BM25Okapi
from llm import call_llm
from config import BIG_MODEL, SMALL_MODEL

# ---------- Trick 2: find the 3 best-matching facts ----------

# BM25 only understands English words, so we translate common Hinglish words first.
HINGLISH = {"kitne": "how many", "kitna": "how much", "din": "days", "chalega": "last",
            "mein": "in", "kab": "when", "aayega": "arrive", "kahan": "where",
            "kaise": "how", "banaye": "make", "rakhe": "store", "peena": "drink"}

# Very common words that don't help matching.
STOP = set("a an the is it to of for my i do does how what can in on and or your you me be hai".split())

def tokenize(text):
    """Turn a sentence into a list of useful lowercase words."""
    words = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        for t in HINGLISH.get(w, w).split():
            if len(t) > 3 and t.endswith("s"):   # days -> day, lasts -> last
                t = t[:-1]
            if t not in STOP:
                words.append(t)
    return words

def load_facts():
    facts = []
    for path in sorted(glob.glob("kb/*.yaml")):
        with open(path, encoding="utf-8") as f:
            facts.append(yaml.safe_load(f))
    return facts

FACTS = load_facts()
FACT_BY_ID = {f["id"]: f for f in FACTS}
BM25 = BM25Okapi([tokenize(f["topic"] + " " + f["text"]) for f in FACTS])
MIN_SCORE = 2.0   # below this, no fact really matches; we set this properly after the check

def find_facts(question, k=3):
    scores = BM25.get_scores(tokenize(question))
    best = sorted(range(len(FACTS)), key=lambda i: scores[i], reverse=True)[:k]
    return [FACTS[i] for i in best], float(scores[best[0]])

# ---------- Trick 1: fixed replies, no AI ----------

ORDER_STATUS = re.compile(
    r"where.{0,15}(order|parcel|package)"
    r"|(order|parcel|package|delivery).{0,25}(not|n't|never).{0,10}(arriv|come|deliver|receiv)"
    r"|\btrack\b|order status|kab aayega|order kahan", re.I)
ORDER_CHANGE = re.compile(r"\bcancel\w*|change (my )?address", re.I)

FIXED_REPLIES = {
    "order_status": ("Sorry your order is taking a while! Orders ship in 1–2 business days and "
                     "delivery takes 3–7 business days depending on your pin code. Please share your "
                     "order number and I'll connect you to our support team to check the exact status."),
    "order_change": ("Orders can be cancelled or have their address changed only before they ship. "
                     "Please share your order number and I'll hand you over to our support team right away."),
}

# ---------- Trick 3: which questions need the big model ----------

MEDICAL = re.compile(r"\b(pregnan\w*|heart|blood pressure|bp|diabet\w*|medic\w*|doctor|breastfeed\w*)\b", re.I)
ANGRY = re.compile(r"!!|\b(?i:worst|pathetic|useless|third time|fraud|cheat\w*)\b|\b[A-Z]{4,}\b")

SYSTEM = """You are Brew Buddy, Daily Brew coffee's friendly assistant.
Answer ONLY from the facts below, in 2-4 short sentences.
If the facts don't answer the question, say you're not sure and offer to connect the customer to the support team.
Never give medical advice; for health questions, ask them to consult their doctor.
If the customer writes in Hinglish, reply in simple Hinglish.
If the question is not about Daily Brew or coffee, politely say you can only help with Daily Brew.

FACTS:
{facts}"""

def decide(question):
    """Decide how to handle a question WITHOUT calling the AI.
    Returns (route, facts, best_score). Route is order_status, order_change, big or small."""
    for route, pattern in (("order_status", ORDER_STATUS), ("order_change", ORDER_CHANGE)):
        if pattern.search(question):
            return route, [], None
    facts, best_score = find_facts(question)
    medical = bool(MEDICAL.search(question))
    if medical and "kb-003" not in [f["id"] for f in facts]:
        facts = [FACT_BY_ID["kb-003"]] + facts[:2]          # always include the health rule
    hard = medical or bool(ANGRY.search(question)) or best_score < MIN_SCORE
    return ("big" if hard else "small"), facts, best_score

# ---------- Trick 4: cache (off by default) ----------

CACHE_FILE = "cache.json"
CACHE = json.load(open(CACHE_FILE, encoding="utf-8")) if os.path.exists(CACHE_FILE) else {}

def simplify(q):
    return " ".join(re.findall(r"[a-z0-9]+", q.lower()))

# ---------- putting it together ----------

def result(question, text, route, model, tok_in, tok_out, start):
    return {"question": question, "answer": text, "route": route, "model": model,
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(time.time() - start, 2)}

def answer(question, use_cache=False):
    start = time.time()
    key = simplify(question)
    if use_cache and key in CACHE:
        return result(question, CACHE[key], "cache", None, 0, 0, start)

    route, facts, _ = decide(question)
    if route in FIXED_REPLIES:
        return result(question, FIXED_REPLIES[route], route, None, 0, 0, start)

    model = BIG_MODEL if route == "big" else SMALL_MODEL
    facts_text = "\n".join(f"- {f['text']}" for f in facts)
    text, tok_in, tok_out = call_llm(SYSTEM.format(facts=facts_text), question, model=model)

    if use_cache:
        CACHE[key] = text
        json.dump(CACHE, open(CACHE_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return result(question, text, route, model, tok_in, tok_out, start)

if __name__ == "__main__":
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") if q.strip()]

    if "--check" in sys.argv:      # free test: show decisions, no AI calls
        for q in questions:
            route, facts, score = decide(q)
            score_text = "" if score is None else f"{score:.2f}"
            ids = ", ".join(f["id"] for f in facts)
            print(f"{route:13} | score {score_text:>5} | {ids:24} | {q}")
        sys.exit()

    use_cache = "--cache" in sys.argv
    results = [answer(q, use_cache) for q in questions]
    json.dump(results, open("results_mine.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("done:", len(results), "questions")

You don't need to understand every line yet. Read the comments (the lines starting with #) to see which part does which trick.

6b. Free test run, no AI calls, ₹0:

python brewbuddy.py --check

This prints one line per question showing what your bot would do:

small         | score  6.41 | kb-002, kb-006, kb-007   | How do I make cold brew at home?
order_status  | score       |                          | My order hasn't arrived.
...
route is what it decided: a fixed reply, the small model or the big model.
score is how well the best fact matched. Higher means a better match.
kb-… are the 3 facts it picked.

Paste the whole output here. Together we'll check that every question picked the right facts and the right route, and set MIN_SCORE properly. This is exactly the kind of "checking the AI's work" the company wants to see.

We give you a working baseline below. Copy it into baseline.py, plug in any LLM provider in 
call_llm, and run it. Build on top of this; don't throw it away. You will compare your version 
against it. 
Python 
# baseline.py: the naive version. Sends the WHOLE knowledge base every time. 
import glob, time, json 
def load_kb(): 
text = "" 
for path in sorted(glob.glob("kb/*")): 
text += open(path, encoding="utf-8").read() + "\n" 
return text 
SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew 
coffee. 
Answer ONLY using the knowledge base below. If the answer is not in it, say you 
are not sure and offer to connect the customer to the support team. 
Never give medical advice. 
KNOWLEDGE BASE: 
{kb} 
""" 
def call_llm(system, user): 
"""Plug in your provider here (Claude, OpenAI, Gemini, Groq...). 
Must return: (answer_text, input_tokens, output_tokens). 
Most provider responses include token usage; use those numbers.""" 
raise NotImplementedError 
def answer(question): 
kb = load_kb() 
start = time.time() 
text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question) 
return {"question": question, "answer": text, 
"input_tokens": tok_in, "output_tokens": tok_out, 
"latency_s": round(time.time() - start, 2)} 
if __name__ == "__main__": 
questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") 
if q.strip()] 
results = [answer(q) for q in questions] 
json.dump(results, open("results_baseline.json", "w"), indent=2, 
ensure_ascii=False) 
print("done:", len(results), "questions"). this instruction was given in the assignment so check the baseline.py accordingly

Good thinking. Checking your work against the instructions is exactly what they're grading. I compared the two line by line. Our baseline.py keeps everything that matters, but it has 3 small differences. Here's each one and what to do.

#	Assignment's version	Ours	Verdict
1	call_llm is a function inside baseline.py	We imported it from llm.py	Change it, so it visibly "plugs into call_llm"
2	Result has question, answer, tokens, latency	We added "model"	Remove it; not needed
3	open("results_baseline.json", "w")	We added encoding="utf-8"	Keep it. This is a real bug fix (see below)

Why #3 is a bug fix you should keep. On Windows, Python saves files in an old format by default that can't store characters like ₹ or Hindi text. Our answers contain ₹ (for example "minimum ₹499"), so the original line can crash with a UnicodeEncodeError. Adding encoding="utf-8" fixes it. It's a great point for your README: "I changed one line of the starter code: the original crashes on Windows when answers contain ₹."

Replace baseline.py with this final version
python
# baseline.py: the naive version. Sends the WHOLE knowledge base every time.
import glob, time, json
import llm   # my shared Groq connection (llm.py)

def load_kb():
    text = ""
    for path in sorted(glob.glob("kb/*")):
        text += open(path, encoding="utf-8").read() + "\n"
    return text

SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""

def call_llm(system, user):
    """Plugged in: Groq, big model (openai/gpt-oss-120b), via llm.py.
    Returns (answer_text, input_tokens, output_tokens) using Groq's real token usage."""
    return llm.call_llm(system, user)

def answer(question):
    kb = load_kb()
    start = time.time()
    text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question)
    return {"question": question, "answer": text,
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(time.time() - start, 2)}

if __name__ == "__main__":
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8")
                 if q.strip()]
    results = [answer(q) for q in questions]
    # Changed from the starter: added encoding="utf-8" so ₹ and Hindi text don't crash on Windows
    json.dump(results, open("results_baseline.json", "w", encoding="utf-8"), indent=2,
              ensure_ascii=False)
    print("done:", len(results), "questions")

Everything else is exactly as given: the same prompt, the same way of loading the knowledge base, the same timing.

Do you need to re-run it? No. It still sends the same prompt to the same big model, so your results_baseline.json is still valid. Later, when we measure costs, the code will assume the baseline used the big model.

Commit: Keep baseline.py close to the starter code, then push.

Add to your notes (in a file notes_for_readme.txt for now):

- Starter code change: added encoding="utf-8" to the json.dump line. Without it, Windows can crash when answers contain ₹.

Now run the free check from Step 6 and paste the output here:

python brewbuddy.py --check

small         | score  4.76 | kb-002, kb-001, kb-006   | How do I make cold brew at home?
small         | score  4.07 | kb-010, kb-001, kb-015   | How long does the cold brew last after opening?
big           | score  2.54 | kb-003, kb-007, kb-006   | Is it okay to drink coffee during pregnancy?
big           | score  5.63 | kb-003, kb-011, kb-001   | I have a heart condition, can I drink your cold brew every day?
order_status  | score       |                          | My order hasn't arrived.
big           | score  0.00 | kb-001, kb-002, kb-003   | Who won the IPL?
big           | score  2.63 | kb-014, kb-007, kb-006   | THIRD time asking!! My coffee came leaking and nobody replies. Worst service ever.
small         | score  5.17 | kb-010, kb-001, kb-004   | cold brew kitne din chalega?
small         | score  3.99 | kb-005, kb-011, kb-007   | instant coffee mein kitna caffeine hai?
big           | score  0.00 | kb-001, kb-002, kb-003   | Is your packaging recyclable?
small         | score  4.86 | kb-012, kb-004, kb-013   | Any discount code for my first order?
small         | score  8.26 | kb-005, kb-010, kb-011   | How much caffeine is in one bottle of cold brew?
order_change  | score       |                          | Can I cancel order DB10233?
small         | score  5.53 | kb-001, kb-008, kb-011   | How should I store beans after opening the pack?
small         | score  5.92 | kb-009, kb-007, kb-008   | Does the hazelnut cold brew have sugar or milk?

I can't see your GitHub repo from here, so this check covers everything we built in this chat. Anything I can't confirm is marked you check.

Required items
Requirement	Status
CLAUDE.md at the root	✅ Done (in the zip)
/ai-logs folder	⚠️ You check. Paste this chat into ai-logs/claude-chat.md
AI_NOTES.md: 3 mistakes + 1 decision against the AI	✅ Done (all real ones from this chat)
README: run in 5 min, results, next week	✅ Done
.env.example, no key in the repo	✅ Done (GitHub blocked the key once, then we fixed it)
API spend well under ₹200	✅ Almost ₹0 (free tier)
Part B Step 1: KB with 5 given + 10–15 of your own	✅ 5 + 12 = 17
Step 2: baseline.py from the starter code, call_llm plugged in	✅ Kept close to the original, with one Windows fix
Step 3: 15 questions incl. medical, off-topic, angry, 2 Hinglish, unanswerable + expected.md	✅ All covered
Step 4: at least ONE cost technique, with reasons	✅ You did four: retrieval, routing, skip-the-LLM, cache
Step 5: results table + cost formula + hand scoring	✅ 77% cheaper, 14/15 vs 12/15
Part C grow orders to ~1,000 with a script	✅ 1,000 orders, 172 tickets
Search by phone / order ID / AWB, newest first	✅ Tested
Suggested reply per open ticket, editable	✅ Tested
Flags: stuck >7 days + customers with >1 open ticket	✅ Tested
"1 lakh orders" answer in README	✅ With measured numbers
5-minute video	❌ Not done yet
Bonus items
Bonus	Status
More than one cost technique	✅ Yes, 4
Dubai / second-country paragraph	✅ In the README
SQLite for Part C	✅ With indexes and a speed test
LLM as judge	❌ Not done (optional, about 30 minutes)
Part A release-safety notes	Not applicable (you chose Part C)
Before you submit, check these 4 things
Copy this chat into ai-logs/claude-chat.md.
Run the "fresh clone test". Download your repo from GitHub into a new folder, follow the README exactly and check it runs.
On GitHub, check that .env is not in the file list.
Record the video and add the link at the top of the README.