"""Source for content/courses/ai-operations-engineering.json (run: python3 content/courses/src/ai_operations_engineering.py).

AI for Operations and Engineering Work. V5.170 (Dec 2026).
Case company: Lynn Creek Fabrication (fictional, 70 people, Vancouver).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import step, E, write

M1 = [
step("Two kinds of AI on the shop floor", 6, r"""
<p>Artificial intelligence (AI) is software that does tasks we normally link with human thinking, such as writing, recognizing a picture or estimating what comes next. In plants and engineering offices you will meet two main kinds. They need different data, they fail in different ways, and you check them differently.</p>
<h3>Generative AI: makes a draft</h3>
<p><strong>Generative AI</strong> creates new content: text, code, tables or pictures. A chat assistant is the common example. It was trained on a very large collection of text, and it builds its answer one piece at a time from patterns in that text. You can start using it today, with no data project. Its weak point is that it can write something false in a calm, confident voice.</p>
<h3>Predictive AI: makes an estimate</h3>
<p><strong>Predictive AI</strong> learns from past records and gives a number, a class or an alarm. Will this bearing fail soon? Is this part good or bad? How many brackets will customers order next month? It needs data from <em>your</em> plant, with enough past examples of the thing you want to predict. Its weak point is poor, short or out-of-date data.</p>
<table><thead><tr><th>Question</th><th>Generative</th><th>Predictive</th></tr></thead><tbody>
<tr><td>Typical output</td><td>Draft, summary, code</td><td>Number, class, alarm</td></tr>
<tr><td>What it needs</td><td>A clear request and the right documents</td><td>Clean history from your own process</td></tr>
<tr><td>How it goes wrong</td><td>Invents or mixes up facts</td><td>False alarms and missed events</td></tr>
<tr><td>How you check it</td><td>Compare with the source</td><td>Compare with what really happened</td></tr>
</tbody></table>
<p>Some products mix both. A maintenance system may use a predictive model to raise an alarm and a chat assistant to explain it. Ask which part produced the statement you are reading, then check it the matching way.</p>
<h3>The company in this course</h3>
<p>We follow <strong>Lynn Creek Fabrication</strong>, a fictional 70-person metal fabrication shop in Vancouver. It cuts, bends and welds steel for local builders and equipment makers. You will meet Dana, the operations manager; Raj, the maintenance lead; Mei, the quality lead; Luis, the planner; and Anika, a professional engineer. They have one company-approved chat assistant, a lot of spreadsheets and no data scientist. That is a common starting point, and it is enough for most of this course.</p>
<p>You do not need to write code. If you have never used a chat assistant, the free course AI Awareness for Everyone is a gentle first step.</p>
""", ["Generative AI makes drafts; predictive AI makes estimates from past records.",
      "Generative AI can start with a good request; predictive AI needs clean history from your own process.",
      "Check a draft against its source, and check a prediction against what really happened."],
 "List the software you use at work that claims to include AI. For each, write whether the output is a draft or an estimate, and how you check it today.",
 "A supplier offers software that learns from two years of motor vibration readings and warns of likely failures. Which kind of AI is this?",
 ["Predictive AI, because it estimates from past records", "Generative AI, because it creates a new warning message each time", "Generative AI, because it was trained on a large set of data", "Neither, because AI only means software that can hold a chat"], 0,
 "It estimates a future event from history in your plant, which is predictive AI."),

step("Which tasks fit AI, and which do not", 7, r"""
<p>The best first question is not "What can AI do?" It is "What happens if AI is wrong here, and would I notice?" That one question sorts most tasks in a plant.</p>
<h3>Three tests for a task</h3>
<ol><li><strong>Can I check it?</strong> You, or someone near you, must be able to tell a right answer from a wrong one faster than doing the job from zero.</li>
<li><strong>What harm can an error do?</strong> A clumsy sentence in a shift report costs a minute. A wrong lifting weight can kill.</li>
<li><strong>May I share the input?</strong> Some drawings, customer files and staff records must not go into the tool. The next lesson covers this.</li></ol>
<p>A task that passes all three is a good first task. If it fails the second, AI may still help you prepare, but a qualified person does the work and signs for it.</p>
<h3>Good, careful and never</h3>
<table><thead><tr><th>Group</th><th>Examples</th><th>Rule</th></tr></thead><tbody>
<tr><td>Good fit</td><td>Tidying a shift report, first draft of a work instruction, spreadsheet formulas, meeting notes</td><td>AI drafts, the user checks</td></tr>
<tr><td>With care</td><td>Checking a calculation, summarizing a design standard, listing possible causes of a defect</td><td>AI assists, a qualified person decides and signs</td></tr>
<tr><td>Not for AI</td><td>Declaring a machine locked out, releasing a held part, approving a structural design, bypassing a guard or alarm</td><td>A trained person decides, using the real procedure and the real equipment</td></tr>
</tbody></table>
<h3>Why some decisions stay with people</h3>
<p>A chat assistant has not walked to the machine. It cannot see that a guard is missing, that the drawing on the bench is an old revision or that the operator is new. It also cannot be responsible. When something goes wrong, the employer, the supervisor and the professional who signed are the ones who answer for it.</p>
<p>The same applies to machine control. Do not connect a chat assistant to a machine controller or let it change settings. Any change to a control system or a safety device goes through your employer's change procedure and qualified people.</p>
<h3>At Lynn Creek</h3>
<p>Dana asked each lead for five tasks and ran the three tests. Shift reports passed: they are easy to check, low in harm and hold no customer drawings. "Work out sling loads for odd-shaped frames" failed the harm test. It stayed with the rigging supervisor and Anika.</p>
""", ["Ask first: what happens if AI is wrong here, and would I notice?",
      "Good first tasks are easy to check, low in harm and free of restricted data.",
      "Lockout, part release, design approval and safety bypasses are never AI decisions."],
 "Write down five tasks from your week. Mark each one yes or no on the three tests. Circle the task with three passes that you do most often.",
 "Which of these is the best first AI task for a production supervisor?",
 ["Turning rough shift notes into a clear report", "Deciding whether a machine is safely locked out", "Choosing the sling size for an unusual heavy lift", "Releasing parts that failed the final inspection"], 0,
 "The supervisor can check it quickly against the notes, and an error does little harm. The others are safety or release decisions."),

step("Drawings, customer data and privacy", 8, r"""
<p>When you paste text or upload a file, it usually leaves your computer and goes to the tool provider's servers. Before you do that, know what you are holding, whose it is, and what the tool may do with it.</p>
<h3>Four kinds of information to stop and think about</h3>
<ul><li><strong>Customer drawings and specifications.</strong> They usually belong to the customer. A non-disclosure agreement (NDA, a contract to keep information secret) may forbid sharing them with any outside service.</li>
<li><strong>Your own know-how.</strong> Prices, margins, process settings and supplier terms are worth protecting.</li>
<li><strong>Personal information.</strong> Names, injury details, attendance and performance notes. In British Columbia, the Personal Information Protection Act (PIPA) covers most private businesses, and it includes information about employees. Your company stays responsible for information under its control, even when a software provider holds it. Federally regulated businesses, such as banks and airlines, follow the federal privacy law instead.</li>
<li><strong>Licensed documents.</strong> Standards are copyrighted. ISO's licence terms, for example, do not allow its publications to be used with AI tools, even in a prompt, without separate permission. Check the terms before you upload any standard.</li></ul>
<p>Defence work adds a stricter layer. Some parts, drawings and technical data are controlled goods under federal law. Showing or sending them to a person or company that is not registered or exempt can be an offence, even if the customer agrees. Keep them out of chat assistants and speak to your company's designated official for controlled goods.</p>
<h3>Approved tool, approved data</h3>
<p>A free public account and a business contract can look the same on screen and be very different in the contract. Before approving a tool, someone should answer: Is our input used to train the model? Where is it stored, and for how long? Who can see it? Can we delete it? Write the answers down and check them again when the contract changes.</p>
<h3>A simple colour rule</h3>
<table><thead><tr><th>Colour</th><th>Examples at Lynn Creek</th><th>Rule</th></tr></thead><tbody>
<tr><td>Green</td><td>Public web pages, general questions, invented sample data</td><td>Any approved tool</td></tr>
<tr><td>Yellow</td><td>Downtime logs, internal procedures, prices and process settings</td><td>Company-approved tool only, with names removed</td></tr>
<tr><td>Red</td><td>Customer drawings and files, licensed standards, injury and other sensitive staff records</td><td>Not in any AI tool unless the customer or publisher permits it in writing, or, for staff records, your privacy officer confirms that the law allows it. Management must also approve</td></tr>
<tr><td>Never</td><td>Passwords, controlled goods</td><td>Never in a chat assistant. Controlled goods stay with people and systems cleared under the federal Controlled Goods Program</td></tr>
</tbody></table>
<h3>Remove what the task does not need</h3>
<p>Privacy regulators advise using anonymized data in prompts where possible. Replace "Marco missed the clamp again" with "an operator missed a clamp". Take care: "the only night-shift welder" still points to one person. Changing a customer's name on a drawing does not make the drawing yours to share.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Office of the Privacy Commissioner of Canada and provincial and territorial counterparts (2023), <a href="https://www.priv.gc.ca/en/privacy-topics/technology/artificial-intelligence/gd_principles_ai/" rel="noopener">Principles for responsible, trustworthy and privacy-protective generative AI technologies</a></li>
<li>Office of the Information and Privacy Commissioner for BC (2015), <a href="https://oipc.bc.ca/guidance-documents/1438" rel="noopener">A Guide for Businesses and Organizations to British Columbia's Personal Information Protection Act</a></li>
<li>Canadian Centre for Cyber Security (2025), <a href="https://www.cyber.gc.ca/en/guidance/generative-artificial-intelligence-ai-itsap00041" rel="noopener">Generative artificial intelligence, ITSAP.00.041</a></li>
<li>ISO, <a href="https://www.iso.org/home/store/terms-conditions-licence-agreeme.html" rel="noopener">Terms and conditions, licence agreement</a> (read December 2026)</li>
<li>Government of Canada, <a href="https://laws-lois.justice.gc.ca/eng/acts/D-1/page-3.html" rel="noopener">Defence Production Act</a>, sections 37 and 45 (controlled goods)</li>
</ul>
""", ["Customer drawings, know-how, personal information and licensed standards all need care before sharing.",
      "Approve the tool and the type of data, not only the tool.",
      "Remove names and details the task does not need; red information stays out."],
 "Pick three files you used this week. Give each a colour using the table. For any red file, write down who owns the information.",
 "Mei wants AI to explain a customer's drawing. The NDA forbids sharing it with outside services. What should she do?",
 ["Keep it out and ask the customer for written consent", "Cover the customer's name and logo, then upload the drawing", "Upload it to the approved tool, because the company pays for it", "Type the dimensions in by hand instead of uploading the file"], 0,
 "The contract protects the content, whatever form it is sent in. Only the owner of the drawing can permit sharing it."),

step("The check-before-use habit", 7, r"""
<p>AI errors are hard to see because they look the same as good answers: same tone, same tidy layout. So checking cannot depend on whether something "looks wrong". It has to be a habit you follow every time.</p>
<h3>Why it happens</h3>
<p>A chat assistant predicts likely words. Most of the time likely words are also true, but not always. The US standards body NIST calls false content presented with confidence <strong>confabulation</strong>; many people say "hallucination". NIST also describes <strong>automation bias</strong>: people trust a machine's answer more than they should. A tired supervisor at the end of a shift is an easy target for both.</p>
<h3>Four checks</h3>
<ol><li><strong>Source.</strong> Where does each important fact come from? Open the manual, log or drawing and find it.</li>
<li><strong>Numbers.</strong> Recalculate, or make a rough estimate. Are the units right?</li>
<li><strong>Reality.</strong> Does it match this machine, this revision and this site? Go and look.</li>
<li><strong>Owner.</strong> Who has the knowledge to approve it, and has that person approved it?</li></ol>
<p>Match the effort to the harm. A meeting summary may need only the first check, done quickly. A work instruction needs all four.</p>
<h3>A wrong answer, and how it was caught (invented example)</h3>
<p>Raj asked the assistant: <em>"Write a lockout procedure for a hydraulic press brake."</em> The answer had nine neat steps: stop the machine, switch off the electrical disconnect, apply a personal lock, try the start button, and so on. It read well.</p>
<p>Raj compared it, line by line, with the approved procedure and the manual for that press brake, and then with the machine itself. The draft left out two energy sources. Pressure can stay in the hydraulic system after the power is off, and you often cannot see it. The heavy ram can also fall under its own weight unless it is lowered or blocked as the approved procedure says. Someone following the draft could have been crushed.</p>
<p>The assistant had written a general procedure for a general machine. Lynn Creek already had an approved lockout procedure for that press brake. Raj deleted the draft, and lockout went on the "not for AI" list. In BC, lockout must meet Part 10 of the Occupational Health and Safety Regulation, which also requires workers to verify that energy sources are locked out before work starts.</p>
<p>This course is introductory. For real lockout, use your employer's procedure and qualified people.</p>
<h3>Sources</h3>
<ul class="sources">
<li>NIST (2024), <a href="https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf" rel="noopener">Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, NIST AI 600-1</a></li>
<li>WorkSafeBC, <a href="https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-10-de-energization-and-lockout" rel="noopener">OHS Regulation Part 10: De-energization and Lockout</a></li>
</ul>
""", ["Wrong answers look as tidy as right ones, so check by habit and not by feeling.",
      "Four checks: source, numbers, reality and owner.",
      "A general AI answer does not know your machine; go and look."],
 "Take one AI answer you used recently, or make a new one today. Run the four checks and write down what you changed.",
 "Raj's AI lockout draft was well written but dangerous. Which check found the problem?",
 ["Comparing it with that machine and its approved procedure", "Asking the assistant if it was confident in every step", "Correcting the spelling and the step numbers", "Making the first prompt longer and more polite"], 0,
 "The approved procedure for that machine listed the stored pressure and the raised ram. The general draft left them out."),
]

M2 = [
step("SOPs, work instructions and shift reports", 8, r"""
<p>Writing is where most operations people save time first. The rule is simple: <strong>you supply the facts, AI supplies the structure</strong>. If you ask it to supply the facts too, it will fill the gaps with guesses.</p>
<h3>A shift report from rough notes</h3>
<p>Dana's supervisors write one report per shift. They used to spend 40 minutes typing from a notebook. In the trial they dictate notes with a company-approved tool, take out names and injury details, and use this prompt. An injury goes into the company's incident form, not into the chat. The report says only 'see incident form'.</p>
<p><strong>Example prompt:</strong> <em>"Turn the notes below into a shift report. Use only facts in the notes. Headings: Safety, Output, Downtime, Quality, Handover. Give downtime in minutes. If something is missing or unclear, write 'CHECK' and ask me; do not guess. Maximum 200 words. Notes: ..."</em></p>
<p>Three parts do the work: the headings, the ban on outside facts, and the instruction to mark gaps.</p>
<h3>A work instruction or SOP</h3>
<p>A <strong>standard operating procedure (SOP)</strong> describes the agreed way to do a job. A <strong>work instruction</strong> gives the detailed steps for one task. Start from how the job is really done: watch it, record the operator talking through it, after you explain the purpose and get permission, and note the settings. Take names out of the transcript before you use it.</p>
<p><strong>Example prompt:</strong> <em>"Draft a work instruction from this transcript for a new operator who reads English as a second language. One action per step, starting with a verb. Put any warning before the step it applies to. Keep every setting exactly as I gave it. List at the end anything the transcript does not say, such as protective equipment, tolerances or who approves the first part."</em></p>
<p>The list of gaps is often the best part. Then the operator tries the draft at the machine, the supervisor corrects it, and the document owner approves it through your normal document control.</p>
<h3>Is it worth it? Count the whole job</h3>
<p>Lynn Creek runs two shifts over 22 working days, so it writes 44 reports a month. Before the trial, Dana estimates 8 minutes to prompt and draft and 10 minutes to check, with a further 30 minutes of rework on about 10% of reports. Lesson 13 shows what the clock said.</p>
\[ t_{AI} = 8 + 10 + 0.10 \times 30 = 21 \text{ min} \]
<p>The saving is \(40 - 21 = 19\) minutes a report, not the 32 minutes you see if you count drafting only. Over 44 reports that is 13.9 hours a month. At a loaded labour cost of $48 an hour it is worth about $669 a month. After $60 a month for the tool, the net value is about <strong>$7,306 a year</strong>. The calculator after lesson 8 uses these numbers.</p>
""", ["You supply the facts; AI supplies the structure and marks what is missing.",
      "A draft instruction must be tried at the machine and approved by its owner.",
      "Count drafting, checking and rework before you claim a saving."],
 "Take your last shift report or a page of rough notes. Remove names, use the first prompt in your approved tool, and list every fact you had to correct.",
 "Which instruction does the most to stop AI from inventing facts in a shift report?",
 ["Use only my notes and mark any gaps CHECK", "Write as an expert plant manager with 20 years of experience", "Make the report as complete and as professional as possible", "Keep it under 200 words and use the five standard headings"], 0,
 "Limiting it to your notes, and giving it a way to show a gap, removes the reason to guess. Asking for completeness invites invention."),

step("Spreadsheets and downtime logs", 8, r"""
<p>AI can turn a messy log into a useful summary in minutes. It can also add the wrong column without telling you. Good analysis starts with cleaning the data and ends with a total you can prove.</p>
<h3>Prepare the log</h3>
<ul><li>One row per event, one unit per column, one name per reason.</li>
<li>Remove operator names unless you truly need them.</li>
<li>Work on a copy. Keep the original file unchanged.</li>
<li>Write down two <strong>control totals</strong> yourself first: the number of rows and the total downtime.</li></ul>
<h3>Ask for the method, not only the answer</h3>
<p><strong>Example prompt:</strong> <em>"This table lists stops on press brake 2 over four weeks. Before any analysis, tell me the number of rows, the total downtime in hours, and any rows with missing, repeated or strange values. Do not fix them; list them. Then total the hours and count the stops by reason, largest first. Use code or spreadsheet formulas for the arithmetic and show me what you used."</em></p>
<p>The last sentence matters. A chat assistant can make mistakes when it adds up a long list as text. Tools that run code or write formulas are much more reliable, and you can inspect the formula.</p>
<h3>The worked example</h3>
<table><thead><tr><th>Reason</th><th>Stops</th><th>Hours</th><th>Share</th></tr></thead><tbody>
<tr><td>Waiting for material</td><td>19</td><td>9.5</td><td>31.7%</td></tr>
<tr><td>Tool change</td><td>14</td><td>7.0</td><td>23.3%</td></tr>
<tr><td>Hydraulic fault</td><td>3</td><td>6.0</td><td>20.0%</td></tr>
<tr><td>Backgauge sensor</td><td>10</td><td>3.5</td><td>11.7%</td></tr>
<tr><td>Missing program</td><td>5</td><td>2.5</td><td>8.3%</td></tr>
<tr><td>Other</td><td>3</td><td>1.5</td><td>5.0%</td></tr>
<tr><td><strong>Total</strong></td><td><strong>54</strong></td><td><strong>30.0</strong></td><td><strong>100%</strong></td></tr>
</tbody></table>
<p>The press brake was planned to run 160 hours, so its <strong>availability</strong> (run time divided by planned time) was \((160 - 30)/160 = 81.3\%\). The top three reasons make up 22.5 of the 30 hours, or 75%.</p>
<h3>A wrong answer, and how it was caught (invented example)</h3>
<p>The first AI summary showed a total of 24.1 hours, with hydraulic faults last at 0.1 hours. Raj's control total was 30.0. The log's column was in minutes, but on the three hydraulic faults the night shift had typed "2", meaning two hours. AI read them as two minutes each. Without the control total, the fault that costs the most time per stop would have dropped to the bottom of the list.</p>
<h3>What the table does not tell you</h3>
<p>A ranking shows <em>where</em> time was lost, not <em>why</em>. Material is late for a reason that is not in the log. Ask AI for questions to investigate, then go to the floor and ask people.</p>
""", ["Write down the row count and the total yourself before AI touches the data.",
      "Ask for formulas or code, and ask it to list strange values instead of fixing them.",
      "A ranking shows where time is lost; the reason why is found on the floor."],
 "Take one month of a downtime, scrap or delay log. Record the row count and total, then use the example prompt and compare.",
 "AI reports total downtime of 24.1 hours. Your own control total is 30.0 hours. What should you do next?",
 ["Find the rows that explain the 5.9-hour gap", "Use 24.1, since software adds up better than people do", "Report the average of the two totals, about 27 hours", "Ask for the same summary again and use the new total"], 0,
 "A gap means some rows were misread or missed. Finding them fixes the ranking as well as the total."),

step("Checking calculations, units and code", 8, r"""
<p>AI can be a useful second pair of eyes on a calculation. It is a poor <em>only</em> pair of eyes. Use it to find questions, and use your own method to settle the number.</p>
<h3>Ask for a check, not a blessing</h3>
<p>"Is this right?" often gets a friendly yes. Give the problem and ask for an independent answer first.</p>
<p><strong>Example prompt:</strong> <em>"Find the total mass in kg of 10 steel plates, each 2,400 mm x 1,200 mm x 12 mm, density 7,850 kg/m³. State the formula, convert all units first, carry units through every line, and list your assumptions."</em></p>
<h3>The worked example</h3>
\[ m = \rho\, L\, W\, t\, n = 7850 \times 2.4 \times 1.2 \times 0.012 \times 10 \approx 2713 \text{ kg} \]
<p>One plate is about 271 kg. A quick check for steel plate: each square metre weighs about 7.85 kg per millimetre of thickness. Here, 2.88 m² × 12 mm × 7.85 is also 271 kg.</p>
<h3>A wrong answer, and how it was caught (invented example)</h3>
<p>An early answer said: "The bundle is 2,713 lb, which is about 1,231 kg, so it is within your 2,000 kg hoist limit." The multiplication was correct. The unit label was not. The number was already in kilograms, and the assistant "converted" it a second time.</p>
<p>The receiver did the quick check: 271 kg a plate, ten plates, about 2.7 tonnes. That is well over the hoist's rated load. The bundle was split into smaller lifts. AI may help estimate a mass, but it never decides whether a lift is safe. Confirm the weight from the documents or a scale. A qualified person plans the lift, including rigging weight, sling angles, rated loads and equipment condition.</p>
<h3>Four habits for numbers</h3>
<ul><li><strong>Estimate first.</strong> Write a rough answer before you read the AI answer.</li>
<li><strong>Follow the units</strong> on every line, not only at the end.</li>
<li><strong>Test a case you know.</strong> Try an old job with a proven answer.</li>
<li><strong>Use a second method:</strong> a hand calculation, a validated spreadsheet or the approved software. Asking the same assistant twice is not a second method.</li></ul>
<h3>Formulas, macros and small scripts</h3>
<p>Treat AI-written code like a part from a new supplier: inspect it before use. Ask for comments in plain words. Run it on a copy of the file. Test a normal case, a zero, a blank and a very large value. Save the version you tested. Never run AI-written code on a computer that controls equipment. Any such change goes through your employer's change procedure and qualified people. On an office computer, check your IT rules first, and do not run code that nobody on your team can explain.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Engineers and Geoscientists BC (2024), <a href="https://www.peo.on.ca/sites/default/files/2025-11/EGBC_Use_of_Artificial_Intelligence_in_Professional_Work.pdf" rel="noopener">Practice Advisory: Use of Artificial Intelligence (AI) in Professional Practice</a>, version 1.0 (copy hosted by Professional Engineers Ontario; it describes test cases and checks against known or hand calculations)</li>
</ul>
""", ["Ask AI to solve the problem independently, with units on every line.",
      "Settle the number with your own estimate and a true second method.",
      "Test AI-written formulas and code on a copy, with normal, zero, blank and large values."],
 "Take a calculation from a finished job. Ask your approved tool to solve it from the inputs only, then compare method, units and answer with the proven result.",
 "Which is a true second method for checking an AI calculation?",
 ["A hand calculation from the same inputs", "Asking the same assistant to double-check its own work", "Asking the assistant how confident it is in percent", "Rewording the prompt until the answer stays the same"], 0,
 "A hand calculation does not share the assistant's errors. The other three all rely on the same tool."),

step("Manuals, standards and drawings with sources", 7, r"""
<p>Finding one line in a 400-page manual is slow. AI can find it quickly if you give it the right document and make it show where the answer came from. Without the document, it answers from memory, and memory is where wrong part numbers come from.</p>
<h3>Give it the document and ask for the page</h3>
<p>Many tools can answer from files you supply. This is often called <strong>grounding</strong>: the answer is tied to a known source. It lowers the risk of invention but does not remove it.</p>
<p>Check first that the manual's terms, or the maker, allow you to use it in your approved tool.</p>
<p><strong>Example prompt:</strong> <em>"Answer only from the attached manual. Question: what is the lubrication interval for the backgauge ball screw? Give the interval, the page number, the section title and any conditions. Then list other places in the manual that give a different value. If the manual does not say, answer 'not found'."</em></p>
<p>Then open the page. A page number that you have not opened is not a check.</p>
<h3>A wrong answer, and how it was caught (invented example)</h3>
<p>Raj asked for that interval. The assistant answered "every 500 hours, page 212". Page 212 did say 500 hours, but its table was for the larger model in the same manual. Lynn Creek's model had its own row on page 214: every 200 hours. The quotation was accurate and the answer was still wrong. Raj now puts the model and serial number in the question, and reads the heading of the table as well as the row.</p>
<h3>Standards and codes</h3>
<ul><li><strong>Licence:</strong> check that you may use the document with an AI tool. Some publishers forbid it.</li>
<li><strong>Edition:</strong> the assistant may know an old edition. Confirm which edition your contract, permit or province calls for.</li>
<li><strong>Exact words:</strong> "shall" is a requirement and "should" is a recommendation. A summary can lose that difference. Work from the real clause.</li></ul>
<h3>Drawings</h3>
<p>Tools that read images can miss a small symbol, a revision triangle or a tolerance in the title block. Good uses are low in risk: list the notes, compare two part lists, or suggest questions for the designer. Do not take a dimension for cutting, bending or drilling from an AI reading. Use the controlled drawing, and check its revision.</p>
<h3>Keep a trail</h3>
<p>When an AI-assisted answer affects the work, note four things: the question, the document and revision, the page you opened, and who confirmed it. One line in the job file is enough, and it saves an argument six months later.</p>
<h3>Sources</h3>
<ul class="sources">
<li>ISO, <a href="https://www.iso.org/home/store/terms-conditions-licence-agreeme.html" rel="noopener">Terms and conditions, licence agreement</a> (read December 2026)</li>
<li>CSA Group, <a href="https://store.csastandards.org/store/copyright-permissions/" rel="noopener">Copyright permissions</a> (read December 2026)</li>
</ul>
""", ["Give AI the right document and ask for the page, the conditions and any conflicting values.",
      "Open the page yourself and confirm it is for your model and revision.",
      "Never cut, bend or drill from a dimension that AI read off a drawing."],
 "Choose one question you often look up in a manual you may use. Ask it with the example prompt, open the page, and check the model and conditions.",
 "AI gives a torque value and a correct page number. Which check is still needed?",
 ["That the page applies to your exact model", "That the assistant gives the same page when asked again", "That the wording of the answer matches the manual's style", "That the answer came back in a reasonable amount of time"], 0,
 "A real page can still belong to another model, size or condition. Read the heading and the notes."),
]

M3 = [
step("Maintenance, from good logs to prediction", 8, r"""
<p>Many people hear "AI in maintenance" and think of machines that announce their own failures. That is possible in some plants. For a small shop, the first gains are simpler: better work orders, faster fault finding and a usable failure history.</p>
<h3>Four ways to maintain a machine</h3>
<ul><li><strong>Run to failure:</strong> fix it when it breaks. Fine for cheap parts that are quick to change and safe when they fail.</li>
<li><strong>Fixed interval (preventive):</strong> service it by date or hours.</li>
<li><strong>Condition-based:</strong> act when a measured sign, such as temperature or vibration, passes a limit.</li>
<li><strong>Predictive:</strong> a model uses past records and current signals to estimate when failure is likely.</li></ul>
<h3>Use AI now: history and fault finding</h3>
<p><strong>Example prompt:</strong> <em>"Here are 60 closed work orders for press brake 2, with names removed. Group them by symptom and by part replaced. Show the date, hours run and close-out note for each group. Mark repeat repairs within 30 days. Do not state causes that are not in the notes."</em></p>
<p>Raj's list showed that the hydraulic fault had been "fixed" three times by resetting the pump. A technician then traced a worn pressure switch. AI sorted the paper; a person found the fault.</p>
<h3>What prediction needs</h3>
<p>A Chmltech paper compared maintenance policies on public simulated engine data. A model that estimated remaining life cost less than a fixed interval, but it needed about five recorded failures of the same kind of machine, each with sensor data from start to failure. An alarm tuned on failures needed 12 to 20. The paper estimates that a shop with three press brakes would wait six to seven years for five such failures. The data were simulated and favourable, so treat the savings as best cases. The practical message: keep the maker's service intervals, start a dated failure log now, and save the signals your machines already produce.</p>
<h3>Why false alarms matter</h3>
<p>Suppose four machines run 250 days a year: 1,000 machine-days. Failures are rare, say 4 a year. A model catches 80% of failures and gives a false alarm on 5% of normal days.</p>
<ul><li>True alarms: 0.80 × 4 = 3.2 a year</li>
<li>False alarms: 0.05 × 996 = 49.8 a year</li>
<li>Share of alarms that are real: 3.2 ÷ 53.0 = 6%</li></ul>
<p>About 16 of every 17 alarms would be false, and people would soon ignore them. So ask any vendor two questions: how many failures did you catch, and how many false alarms did we get each month?</p>
<h3>Sources</h3>
<ul class="sources">
<li>Chmltech Online Journal, <a href="../post/predictive-maintenance-when-failures-are-rare-condition-alarms-remaining-life-models-and-fixed-intervals-compared-on-cost">Predictive maintenance when failures are rare</a>, Vol. 106, Issue 42</li>
<li>ISO 17359:2018, <a href="https://www.iso.org/standard/71194.html" rel="noopener">Condition monitoring and diagnostics of machines: General guidelines</a> (title and scope only)</li>
</ul>
""", ["Start with clean work orders and a dated failure log; prediction needs that history.",
      "AI can sort repair history, but a person finds and confirms the fault.",
      "When failures are rare, a small false-alarm rate still produces mostly false alarms."],
 "Open your last 20 work orders for one machine. How many have a date, a symptom, a cause and the part replaced? Fix the form before you buy any model.",
 "A small shop has no dated failure records but wants predictive maintenance. What is the best first step?",
 ["Start a dated log of failures and symptoms", "Buy a model trained on another company's machines", "Ask a chat assistant to estimate each machine's failure date", "Stop fixed-interval service so that more failures are recorded"], 0,
 "A model needs examples to learn from. Stopping needed service to create failures would be costly and unsafe."),

step("Quality, inspection and root cause", 8, r"""
<p>AI can help in quality work in three places: describing defects clearly, checking statistics and looking at pictures. In each one, it proposes and your quality system decides.</p>
<h3>Root cause: ideas, then evidence</h3>
<p>A chat assistant is good at listing possible causes, including ones your team forgot. It has no evidence about your part. So ask for tests, not for a verdict.</p>
<p><strong>Example prompt:</strong> <em>"Brackets from job A are bending 2 degrees over angle. It started Tuesday on press brake 2, when we loaded a new coil. Same material grade. First shift ran a different job. List possible causes under machine, material, method, measurement, people and environment. For each one, give a quick check that would prove it wrong. Do not say which is the root cause."</em></p>
<p>Mei's team ran the cheap checks first. They bent five pieces from the old coil and five from the new coil, in mixed order, with the same tooling and settings. All five new-coil pieces were over angle and none of the old-coil pieces were. The evidence now pointed to the material, and a check of the new coil's thickness and strength came next. The list only suggested where to look.</p>
<h3>A wrong answer, and how it was caught (invented example)</h3>
<p>Mei gave the assistant hole-position data. The target was 50.0 ± 0.3 mm, the average was 50.12 mm and the standard deviation 0.06 mm. It answered: "Capability is 1.67, which is excellent." That was \(C_p\), which ignores whether the process is centred. The measure she needed was \(C_{pk}\), which uses the nearer limit:</p>
\[ C_p = \frac{50.3 - 49.7}{6 \times 0.06} = 1.67 \qquad C_{pk} = \frac{50.3 - 50.12}{3 \times 0.06} = 1.00 \]
<p>She caught it because the average was clearly off target, so a perfect-looking score made no sense. The fix was a machine offset, not a celebration. Capability figures also need a stable process, roughly normal data and enough parts; NIST's handbook suggests about 100 for a real study.</p>
<h3>Cameras that inspect</h3>
<p>A camera model compares each part with examples. A Chmltech paper tested three methods on public pictures at a 1% defect rate. A model that learned from good parts only, set to reject very few good parts, still missed 42% to 73% of defects. Twenty defect pictures helped a second type of model a lot on most products. A 20% change in lighting hurt several set-ups.</p>
<p>So: fix the lighting and position first, photograph every reject, use the camera to assist a careful inspector, and track two numbers: defects that escape and good parts rejected. Release of a held part stays with an authorized person.</p>
<h3>Sources</h3>
<ul class="sources">
<li>NIST/SEMATECH, <a href="https://itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm" rel="noopener">e-Handbook of Statistical Methods: What is process capability?</a></li>
<li>Chmltech Online Journal, <a href="../post/visual-inspection-with-few-defects-golden-images-anomaly-detection-and-supervised-classifiers-compared-on-cost">Visual inspection with few defects</a>, Vol. 106, Issue 43</li>
</ul>
""", ["Ask for possible causes and a check that would disprove each one, not for a verdict.",
      "Know which statistic you need: Cp ignores centring, Cpk does not.",
      "For camera inspection, track escaped defects and good parts rejected."],
 "Take one open quality problem. Use the example prompt with your facts, choose the three cheapest checks and run them this week.",
 "AI says a recent defect 'was caused by operator error'. The team has run no tests. How should Mei treat the statement?",
 ["As one idea to test against evidence", "As the root cause, since AI has seen many similar defects", "As wrong, since AI should never be used in quality work", "As enough reason to retrain the operator before anything else"], 0,
 "The assistant has no evidence about this part. An idea becomes a cause only when a check supports it."),

step("Planning, scheduling and forecasting", 8, r"""
<p>Planning mixes arithmetic, rules and judgment. AI can help with each, but it needs to know your real limits, and it must beat the simple method you already have.</p>
<h3>Forecasting: compare with something simple</h3>
<p>A <strong>forecast</strong> is an estimate of future demand. Do not ask "Is it accurate?" Ask "Is it better than a simple average?" Luis tested an AI forecast for a standard bracket over six weeks, against a flat forecast of 44, the average of the 13 weeks before the test.</p>
<table><thead><tr><th>Week</th><th>Actual</th><th>Simple: 44</th><th>Error</th><th>AI</th><th>Error</th></tr></thead><tbody>
<tr><td>1</td><td>42</td><td>44</td><td>2</td><td>45</td><td>3</td></tr>
<tr><td>2</td><td>38</td><td>44</td><td>6</td><td>41</td><td>3</td></tr>
<tr><td>3</td><td>51</td><td>44</td><td>7</td><td>46</td><td>5</td></tr>
<tr><td>4</td><td>45</td><td>44</td><td>1</td><td>49</td><td>4</td></tr>
<tr><td>5</td><td>40</td><td>44</td><td>4</td><td>43</td><td>3</td></tr>
<tr><td>6</td><td>48</td><td>44</td><td>4</td><td>44</td><td>4</td></tr>
</tbody></table>
<p>The <strong>mean absolute error</strong> (the average size of the miss) is \(24/6 = 4.0\) for the simple method and \(22/6 \approx 3.7\) for AI. That is about 8% better over only six weeks, too little to pay for a new system. Luis kept the simple method and will test again with a year of data.</p>
<p>A Chmltech test on 3,000 retail products found something similar. Moving from a 13-week average to simple exponential smoothing, which gives more weight to recent weeks, cut the four-week error by 13%. Over four weeks, two AI methods used alone came out within about 1% of smoothing. Over 13 weeks, one of them was 12% better, so test at the horizon you order for.</p>
<h3>Scheduling: write down the limits</h3>
<p>A chat assistant is not a scheduling engine. It may produce a neat table that double-books a machine. If you use one for a small plan, state every limit and check every limit.</p>
<p><strong>Example prompt:</strong> <em>"Suggest a sequence for these 8 jobs on one press brake. Limits: one job at a time, 7.5 hours a day, die change 30 minutes when the thickness changes, job 5 due Wednesday noon. Show start and finish times, then a table that tests each limit as met or not met."</em></p>
<p>Luis checks the total hours, the due dates and one random day by hand. For the whole shop he uses the planning system.</p>
<h3>Good uses of a chat assistant in planning</h3>
<ul><li>Turn a messy supplier email into a list of dates and quantities, then check it.</li>
<li>Ask "what if" questions before a meeting: what if the galvanizer is three days late?</li>
<li>Draft the message to a customer about a new date. A person confirms the date first.</li></ul>
<h3>Sources</h3>
<ul class="sources">
<li>Chmltech Online Journal, <a href="../post/do-machine-learning-and-pretrained-models-beat-simple-forecasts-a-test-on-3000-products">Do machine learning and pretrained models beat simple forecasts?</a></li>
</ul>
""", ["Judge a forecast against a simple method on the same weeks.",
      "State every limit in a scheduling request, then test every limit in the answer.",
      "People confirm dates before they go to customers."],
 "Take the last six weeks of demand for one product. Work out the mean absolute error of a simple average. That is the number any AI forecast must beat.",
 "A vendor says its AI forecast is '90% accurate'. What should Luis ask first?",
 ["How it compares with our simple method", "How many other customers have bought the system", "Whether it uses the newest type of AI model available", "Whether the accuracy can be raised to 95% next year"], 0,
 "An accuracy figure alone means little. The question is whether it beats the free method on your own data."),

step("Engineering documents and design reviews", 8, r"""
<p>Engineers can use AI to prepare a review, find gaps and write clearer documents. The professional judgment, and the responsibility, do not move to the software.</p>
<h3>Useful jobs</h3>
<ul><li><strong>Consistency check:</strong> do the specification, drawing list and data sheet give the same pressure, material and revision?</li>
<li><strong>Review questions:</strong> what would a fabricator, an inspector and a maintenance technician ask about this design?</li>
<li><strong>Plain summary:</strong> explain a change to the shop in one page.</li>
<li><strong>Checklist draft:</strong> turn past review comments into a list for the next job.</li></ul>
<p>First confirm in writing that the client allows these documents in your approved tool.</p>
<p><strong>Example prompt:</strong> <em>"You are helping me prepare a design review of a steel equipment platform. From the attached design basis and drawing list, make a table: item, what the documents say, where (document, page), conflict or missing information, question for the designer. Do not judge whether the design is safe or meets a code. List anything you could not read."</em></p>
<p>Anika's table had 14 rows. Nine were real questions, including a load shown as 2.4 kPa in one document and 4.8 kPa in another. Five were wrong or trivial. She resolved the load with the client, then did the review herself.</p>
<h3>What the regulator says</h3>
<p>Engineering is a regulated profession in every province. In 2024, Engineers and Geoscientists BC published a practice advisory on AI. In short, for its registrants:</p>
<ul><li>You remain responsible for work that AI helped to produce.</li>
<li>Do not use a tool if you are not competent to see its risks.</li>
<li>Do not rely on AI output for work with safety or environmental risk unless you understand the process and reasoning behind that output.</li>
<li>Complete a documented risk assessment, as for all professional work. Depending on the risk, checks may include recording the tool version, test cases, inputs and outputs.</li>
<li>If AI produced results or supported design decisions, document that use as you would your own work, and keep project records for at least 10 years.</li>
<li>Work assessed as high-risk needs an independent review by another professional.</li>
<li>Consider client confidentiality and what to tell the client about AI risks.</li></ul>
<p>Alberta's regulator, APEGA, has its own practice notice with a similar message. Rules change, so read the current version from your own regulator. If you are not a registered professional, your job is to send engineering decisions to someone who is.</p>
<h3>A sign-off that means something</h3>
<p>"Checked by Anika" helps only if she could have found an error. A meaningful sign-off has time to review, access to the source documents, the authority to say no, and a record of what was checked. An AI review can come before these steps. It cannot replace one of them.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Engineers and Geoscientists BC (2024), <a href="https://www.peo.on.ca/sites/default/files/2025-11/EGBC_Use_of_Artificial_Intelligence_in_Professional_Work.pdf" rel="noopener">Practice Advisory: Use of Artificial Intelligence (AI) in Professional Practice</a>, version 1.0 (copy hosted by Professional Engineers Ontario)</li>
<li>APEGA (2026), <a href="https://www.apega.ca/news/2026/03/23/guidance-for-registrants-regarding-the-use-of-artificial-intelligence-tools" rel="noopener">Guidance for registrants regarding the use of artificial intelligence tools</a></li>
</ul>
""", ["Use AI to find conflicts, gaps and questions before a design review.",
      "The professional stays responsible and keeps a record of the checks.",
      "A real sign-off needs time, sources, authority to say no and a record."],
 "Take two documents from one finished project that you may use in your approved tool. Ask for a conflict table, then mark each row real, trivial or wrong.",
 "An AI review of a platform design finds no problems. What does this tell the responsible engineer?",
 ["Very little; the engineer must still review it", "The design meets the code, because no conflict was found", "An independent review is no longer needed for this design", "The drawings can be issued with a note that AI checked them"], 0,
 "The tool may have missed or misread something. The engineer's own review and sign-off are still required."),
]

M4 = [
step("Measuring whether AI really helps", 7, r"""
<p>AI often <em>feels</em> faster because the hard first page appears at once. Feeling is not measurement. A small, honest test tells you whether to keep going.</p>
<h3>Why feeling is not enough</h3>
<p>In a 2025 trial by the research group METR, 16 experienced software developers did 246 real tasks, some with AI and some without. With AI they took 19% longer. Afterward, they still believed AI had made them about 20% faster. METR now calls that result out of date: its 2026 update points toward some speed-up with newer tools, but says the evidence is weak. The study was about software, not fabrication. The lasting lesson is the gap between what people felt and what the clock said.</p>
<h3>Four numbers to track</h3>
<table><thead><tr><th>Measure</th><th>How</th></tr></thead><tbody>
<tr><td>Total time</td><td>Prompt, draft, check and rework, timed</td></tr>
<tr><td>Errors</td><td>Mistakes found in the check, and mistakes found later</td></tr>
<tr><td>Use</td><td>Share of tasks where people chose to use it</td></tr>
<tr><td>Result</td><td>What the saved time was used for</td></tr>
</tbody></table>
<p>Measure the old way first, for at least ten tasks. This is your <strong>baseline</strong>. Then time the new way on similar tasks, and include the bad days.</p>
<h3>The worked example, after a real test</h3>
<p>Dana's plan said the review would take 10 minutes and that 10% of reports would need rework. After four weeks the clock said 14 minutes of review and 5% rework.</p>
\[ t_{AI} = 8 + 14 + 0.05 \times 30 = 23.5 \text{ min} \]
<p>The saving is \(40 - 23.5 = 16.5\) minutes a report, or 12.1 hours over 44 reports. That is $581 a month at $48 an hour. After the $60 tool cost, the net is about $6,250 a year, not the $7,306 planned. It is still worth doing, and now the number is believable. Put these values in the calculator and you will get the same answer.</p>
<h3>Hours are not dollars yet</h3>
<p>Nobody sends you a cheque for 12 hours. The time has value only when it is used: a supervisor back on the floor, less overtime, or a quote sent a day earlier. Decide where the time will go before you start, and report that result too.</p>
<h3>Sources</h3>
<ul class="sources">
<li>METR (2025), <a href="https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/" rel="noopener">Measuring the impact of early-2025 AI on experienced open-source developer productivity</a></li>
<li>METR (2026), <a href="https://metr.org/blog/2026-02-24-uplift-update/" rel="noopener">Update on its developer productivity study</a></li>
</ul>
""", ["People can feel faster while the clock shows they are slower.",
      "Track total time, errors, use and result, against a baseline of at least ten tasks.",
      "Saved hours have value only when you decide how to use them."],
 "Choose one task and time it the old way on your next ten jobs. Note checking and correction time separately.",
 "Which time figure should be compared with the old way?",
 ["Prompting, drafting, checking and rework together", "Only the time that the assistant takes to write the draft", "The time on the best day, when everything went smoothly", "The time that users say they save when you ask them"], 0,
 "The whole job is what the shop pays for. Drafting alone hides the review and the rework."),

step("Team rules and accountability", 7, r"""
<p>If there are no rules, people still use AI; they just do it quietly. A short page of clear rules is better than silence, and better than a long policy nobody reads.</p>
<h3>One page is enough to start</h3>
<ol><li><strong>Tools:</strong> which tools are approved, and who to ask about others. If a tool can read email or files, or act in other systems, get IT approval first. Text hidden in a document or email can give it false instructions.</li>
<li><strong>Data:</strong> the colour list from lesson 3.</li>
<li><strong>Tasks:</strong> what is encouraged, what needs a qualified person, and what is not allowed.</li>
<li><strong>Checks:</strong> the four checks, and when to keep a record.</li>
<li><strong>Openness:</strong> say when AI helped with something others will rely on.</li>
<li><strong>Mistakes:</strong> report them quickly, without blame, to one named person.</li></ol>
<h3>Who answers for what</h3>
<table><thead><tr><th>Role</th><th>Answers for</th></tr></thead><tbody>
<tr><td>User</td><td>Checking the output before use or sending</td></tr>
<tr><td>Document owner</td><td>Approving SOPs and work instructions</td></tr>
<tr><td>Qualified person</td><td>Safety, lifting, welding and engineering decisions</td></tr>
<tr><td>Manager</td><td>Approving tools, giving people time to check, acting on errors</td></tr>
</tbody></table>
<p>"The AI said so" is never an answer. The person who uses the output owns it. At the same time, a manager who asks for double the output and gives no time for review has also made a choice, and owns that.</p>
<h3>Bring people with you</h3>
<p>Operators may worry that AI will watch them or replace them. Say what it is for and what it is not for. At Lynn Creek, Dana promised that AI summaries of downtime would not be used to rank operators, and she took names out of the log. She asked a skilled operator to test each new instruction. In return, she got honest logs.</p>
<p>If a tool does monitor workers, by camera, location or performance score, privacy law applies. Get advice before you buy it.</p>
<h3>Treat an AI error like a near miss</h3>
<p>Write down what was asked, what came back, how it was caught and what will change. Share it at the next toolbox talk. Lynn Creek's press brake lockout story taught more than any policy.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Office of the Information and Privacy Commissioner for BC (2015), <a href="https://oipc.bc.ca/guidance-documents/1438" rel="noopener">A Guide for Businesses and Organizations to British Columbia's Personal Information Protection Act</a></li>
<li>Canadian Centre for Cyber Security (2025), <a href="https://www.cyber.gc.ca/en/guidance/generative-artificial-intelligence-ai-itsap00041" rel="noopener">Generative artificial intelligence, ITSAP.00.041</a></li>
</ul>
""", ["One page of rules covers tools, data, tasks, checks, openness and mistakes.",
      "The person who uses the output owns it; managers own the time given to check it.",
      "Report AI errors like near misses, quickly and without blame."],
 "Draft your team's one-page rules with the six headings. Ask one operator and one engineer what is unclear.",
 "An AI-written instruction with a wrong setting reaches the floor and scraps 20 parts. Which response helps most?",
 ["Record how it got through, then fix the approval step", "Ban every use of AI and delete the approved tool for good", "Blame the tool, because the text was written by software", "Discipline the operator who followed the instruction as written"], 0,
 "The gap was in checking and approval. Fixing that step prevents the next one; blame hides it."),

step("Common mistakes and how to avoid them", 6, r"""
<p>When an AI trial disappoints, the software is not always the cause. Often the trouble is in how the work was chosen, asked for or checked. Here are the ones to watch for.</p>
<h3>Mistakes in daily use</h3>
<table><thead><tr><th>Mistake</th><th>What it looks like</th><th>Better</th></tr></thead><tbody>
<tr><td>Trusting the tone</td><td>"It sounded sure"</td><td>Run the four checks every time</td></tr>
<tr><td>Vague request</td><td>"Write an SOP for welding"</td><td>Give facts, reader, format and limits</td></tr>
<tr><td>Asking twice as a check</td><td>Same tool, same error</td><td>Use a second method or a second person</td></tr>
<tr><td>Copying old errors</td><td>AI tidies an out-of-date procedure</td><td>Watch the real job first</td></tr>
<tr><td>Tired approval</td><td>The tenth draft is signed unread</td><td>Shorter drafts, and time set aside to review</td></tr>
</tbody></table>
<h3>Mistakes in choosing projects</h3>
<ul><li><strong>Starting with the hardest problem.</strong> Predictive maintenance on a machine with no failure records will stall. Start where the data and the checker already exist.</li>
<li><strong>Buying before testing.</strong> Ask for a trial on your own data, with your own pass mark written down first.</li>
<li><strong>Automating a broken process.</strong> If nobody follows the current SOP, a better-written one will not help.</li>
<li><strong>No owner.</strong> A tool that belongs to everyone is maintained by no one.</li></ul>
<p>A Chmltech paper scored 14 AI uses for small manufacturers on value and readiness. Its example metal fabricator is invented, and the scores are the author's judgement. For that firm, predictive maintenance was blocked because the data was missing. Help with quotes and orders came first, then rescheduling after a disruption, then a search assistant for internal documents. Your shop may differ, but the order of thinking holds: is it valuable, and are we ready?</p>
<h3>The slow mistake: losing skill</h3>
<p>If new staff only ever edit AI drafts, they may never learn to spot a bad one. Keep some work by hand. Let a junior planner build a schedule before looking at the AI version. Ask an apprentice to estimate the weight before anyone opens an app. The ability to notice "that cannot be right" is what makes every check in this course work.</p>
<h3>When to stop</h3>
<p>Decide this before you start. Good reasons to stop a trial are: checking takes as long as the old way, serious errors reach the floor, or people quietly avoid the tool. Stopping a weak use and trying a better one is a good result, not a failure.</p>
<h3>Sources</h3>
<ul class="sources">
<li>Chmltech Online Journal, <a href="../post/the-smart-manufacturing-ai-stack-for-smes-a-reference-architecture-and-value-map">The smart manufacturing AI stack for SMEs</a>, Vol. 106, Issue 41</li>
</ul>
""", ["Watch for vague requests, weak checks and a poor choice of project.",
      "Choose uses that are valuable and that your data and people are ready for.",
      "Keep doing some work by hand, so people can still spot a wrong answer."],
 "Which mistake in the table is most likely in your team? Write one sentence on how you will prevent it.",
 "Which project is most likely to stall in a small shop?",
 ["Predicting failures on a machine with no records", "Drafting shift reports from the supervisors' notes", "Turning recorded operator talks into draft instructions", "Sorting a year of delivery dates in a clean spreadsheet"], 0,
 "A predictive model has nothing to learn from without records. The other three have both the data and a person who can check."),

step("Your 30-day AI trial plan", 8, r"""
<p>You now have the pieces: a way to choose a task, protect data, write a request, check the answer and measure the result. This last lesson puts them on one page. Copy the table, fill it in and show it to your manager.</p>
<h3>The one-page plan</h3>
<table><thead><tr><th>Item</th><th>Lynn Creek example</th><th style="width:38%">Your plan</th></tr></thead><tbody>
<tr><td>Task</td><td>Shift reports from supervisors' notes</td><td>&nbsp;</td></tr>
<tr><td>Why this task</td><td>44 a month, easy to check, low harm</td><td>&nbsp;</td></tr>
<tr><td>Tool and data colour</td><td>Approved assistant; yellow, names removed</td><td>&nbsp;</td></tr>
<tr><td>Not allowed</td><td>Lockout, lifting, part release, customer drawings</td><td>&nbsp;</td></tr>
<tr><td>Who tries it</td><td>Two supervisors, one per shift</td><td>&nbsp;</td></tr>
<tr><td>Who checks and approves</td><td>The supervisor checks; Dana samples two a week</td><td>&nbsp;</td></tr>
<tr><td>Baseline</td><td>40 minutes a report, timed on ten reports</td><td>&nbsp;</td></tr>
<tr><td>Target</td><td>25 minutes or less, including checking</td><td>&nbsp;</td></tr>
<tr><td>Stop if</td><td>A serious error reaches the next shift, or no time is saved</td><td>&nbsp;</td></tr>
<tr><td>Use of saved time</td><td>One extra floor walk per shift</td><td>&nbsp;</td></tr>
<tr><td>Decision date and person</td><td>Day 30, Dana</td><td>&nbsp;</td></tr>
</tbody></table>
<h3>Week by week</h3>
<ol><li><strong>Days 1 to 7, prepare.</strong> Choose the task, confirm the tool and data, time the old way, write the prompt.</li>
<li><strong>Days 8 to 14, practise.</strong> Do each task both ways. Improve the prompt with every correction.</li>
<li><strong>Days 15 to 25, use and time it.</strong> Record the total time and every error in a simple log.</li>
<li><strong>Days 26 to 30, decide.</strong> Compare with the baseline. Then keep, change or stop, and say why.</li></ol>
<p>One task, two people and 30 days is a small bet. That is the point. You will learn more from one measured trial than from ten demonstrations.</p>
<h3>Where to go next</h3>
<ul><li><strong>Prompting and AI Productivity for Office Work:</strong> more practice in writing requests, templates and team prompt libraries.</li>
<li><strong>AI Agents for Business Operations:</strong> when AI should carry out several steps, and how to keep control of it.</li>
<li><strong>OEE: Measuring and Improving Equipment Effectiveness:</strong> turn the downtime log from lesson 6 into a full improvement program.</li></ul>
<p>The method will outlast any one tool. Tools will change; "What happens if this is wrong, and would I notice?" will still be the right first question.</p>
""", ["Start with one task, a few people and 30 days.",
      "Write the baseline, target, stop rule and decision date before you begin.",
      "End with a decision: keep, change or stop."],
 "Fill in the third column of the plan today. If you cannot fill in a row, that is your first action.",
 "What should happen on day 30 of the trial?",
 ["A named person decides to keep, change or stop", "The tool is rolled out to every department at once", "The trial runs on until everyone in the shop likes it", "The baseline is measured, so the result can be compared"], 0,
 "A trial needs a decision by a named person. The baseline must come at the start, not at the end."),
]

SCEN = dict(
 start="task",
 curve_title="Projected risk control over 12 weeks", curve_from_start=True, curve_start="start", curve_you="Your trial", curve_ref="A well-run trial",
 outcome_label="Outcome · 12 weeks after the start",
 meters=[dict(key="adoption", label="Risk control", unit="%", start=40, floor=10),
         dict(key="trust", label="Team confidence", unit="/100", start=40)],
 nodes={
  "task": dict(week="Week 1", title="Choosing the next task",
   text="Dana has one approved chat assistant and three ideas from her leads at Lynn Creek Fabrication. She asks you which to do next.",
   choices=[
    dict(label="Start with work instructions for the press brakes: operators can test each draft at the machine.", next="data", fx=dict(adoption=9, trust=8),
         why="The facts come from operators, errors are easy to find in a trial run, and people see a benefit quickly."),
    dict(label="Start with lockout procedures: they matter most, so better writing will do the most good.", next="data", fx=dict(adoption=-9, trust=-7),
         why="A missed energy source could kill someone. Raj spends days proving drafts wrong, and approved procedures already exist."),
    dict(label="Let every department pick its own use, so nobody feels left out.", next="data", fx=dict(adoption=-5, trust=1),
         why="People like the freedom, but nobody measures or checks. Three different habits start at once."),
   ]),
  "data": dict(week="Week 2", title="A drawing would make it easier",
   text="Mei says the drafts would improve if she uploaded the customer's part drawings. The contract with this customer has a confidentiality clause.",
   choices=[
    dict(label="Upload them with the title block covered, so the customer cannot be identified.", next="error", fx=dict(adoption=-8, trust=-3),
         why="The clause protects the design, not only the name. Covering the title block changes nothing in the contract."),
    dict(label="Upload them; the approved tool's contract says inputs are not used for training.", next="error", fx=dict(adoption=-6, trust=0),
         why="Tool approval covers Lynn Creek's own data. It does not give permission on the customer's behalf."),
    dict(label="Leave drawings out. Use the operator's steps, and refer to the controlled drawing by number.", next="error", fx=dict(adoption=9, trust=5),
         why="The draft has what it needs, and the operator still works from the controlled drawing and its current revision."),
   ]),
  "error": dict(week="Week 5", title="A wrong setting",
   text="An operator testing a draft notices that the clamping pressure is given in psi, but the machine's gauge reads in bar. The number was copied from another machine's notes. No parts were damaged.",
   choices=[
    dict(label="Correct the number and carry on. No harm was done, and talking about it will scare people.", next="speed", fx=dict(adoption=-6, trust=-5),
         why="The same mistake is probably in other drafts, and nobody else learns to look for it."),
    dict(label="Thank the operator, tell the team, check units in every draft and add a unit check to the approval form.", next="speed", fx=dict(adoption=10, trust=9),
         why="Treating it like a near miss fixes the whole set of drafts and shows that speaking up is welcome."),
    dict(label="Stop the trial until the assistant can guarantee correct units.", next="speed", fx=dict(adoption=-2, trust=-6),
         why="No tool can give that guarantee. The test at the machine worked, and stopping punishes the person who found the error."),
   ]),
  "speed": dict(week="Week 8", title="More, faster",
   text="The first ten instructions are good. The owner asks for 60 more by the end of the month. The two supervisors who approve them are already busy.",
   choices=[
    dict(label="Rank the 60 by scrap and training need, do the top 15, and book approval time for the supervisors.", next="proof", fx=dict(adoption=10, trust=7),
         why="Checking is the bottleneck. Fewer, more useful documents get a real review."),
    dict(label="Ask the assistant to review its own drafts, so the supervisors only need to sign.", next="proof", fx=dict(adoption=-10, trust=-6),
         why="The tool shares its own blind spots. A signature without a review is not a check."),
    dict(label="Issue all 60 marked 'draft', and correct them when operators complain.", next="proof", fx=dict(adoption=-9, trust=-8),
         why="On the floor, a posted sheet is an instruction. Operators would be the ones to find the errors, with real parts."),
   ]),
  "proof": dict(week="Week 12", title="Did it work?",
   text="The owner wants to know if the trial was worth it. You have timing sheets, an error log and many opinions.",
   choices=[
    dict(label="Survey the users. They report saving about half their time, which makes a strong slide.", next=None, fx=dict(adoption=-4, trust=3),
         why="People like being asked, but felt savings and measured savings can be far apart."),
    dict(label="Report the drafting time saved. It is the clearest improvement.", next=None, fx=dict(adoption=-6, trust=-2),
         why="Drafting alone hides checking and correction. The supervisors know that, and trust the figure less."),
    dict(label="Report total time with checking, errors found before and after use, and what the saved time was used for.", next=None, fx=dict(adoption=10, trust=7),
         why="The number is smaller but believable, and the owner can decide what to do next."),
   ]),
 },
 endings=[
  dict(min=74, title="Useful and under control", text="Lynn Creek has a small set of tested instructions, a team that reports errors early and a saving the owner believes. It is ready to choose another task."),
  dict(min=50, title="Helpful, with gaps", text="Some of the work is better, but part of it rests on weak checks or weak data rules. Close those gaps before you add another task."),
  dict(min=0, title="Fast, but not safe to rely on", text="Drafts are quick, but nobody is sure which ones are right, and customer or safety rules were bent. Try again with different choices."),
 ],
 note="A teaching simulation: the effects are illustrative, chosen to reflect common patterns, not measured values.",
)

course = dict(
 id="ai-for-operations-and-engineering-work",
 title="AI for Operations and Engineering Work",
 tagline="Use AI safely in production, maintenance, quality and engineering: good tasks, clear prompts and real checks. No coding needed.",
 summary=("Learn to use AI safely in production, maintenance, quality, planning and engineering work, with prompts, worked numbers and checks. No coding is needed. "
          "You will sort the tasks that fit AI from those that do not, protect drawings and customer data, draft SOPs and shift reports, analyse downtime logs, "
          "check calculations and units, and use manuals with sources. You will see realistic wrong AI answers and how they were caught, measure the time really saved, "
          "and leave with a one-page 30-day trial plan. A fictional Vancouver metal fabrication shop runs through every module."),
 audience=["Production, operations and shift supervisors",
           "Maintenance and quality leads, technicians and planners",
           "Engineers, technologists and designers in industry",
           "Plant and operations managers who set the rules for AI use"],
 outcomes=["Tell generative AI from predictive AI and choose tasks that fit each one",
           "Protect drawings, customer data, personal information and licensed documents",
           "Write prompts for SOPs, shift reports, downtime logs and manuals",
           "Check AI output for source, numbers, reality and owner before you use it",
           "Apply AI to maintenance, quality, planning and design review with human sign-off",
           "Measure the net time saved and run a 30-day AI trial"],
 modules=[
  dict(title="What AI Can and Cannot Do", summary="Generative and predictive AI, tasks that fit, data you must protect and the check-before-use habit.", steps=M1),
  dict(title="Daily Tasks with AI", summary="Prompts and worked numbers for reports, downtime logs, calculations, code and manuals.", steps=M2),
  dict(title="AI on the Floor and in Engineering", summary="Maintenance, quality, planning and design review, with a person who signs off.", steps=M3),
  dict(title="Measure, Set Rules and Start", summary="Proving the benefit, team rules, common mistakes and your 30-day trial plan.", steps=M4),
 ],
 labs=[
  dict(id="aoe-task-sort", type="classify", title="Who should do this task?", after_step=4,
       intro="Nine tasks at Lynn Creek Fabrication, the course's fictional metal shop. For each one, choose the best way to use AI, then check your answers.",
       config=dict(categories=["AI drafts, the user checks", "AI assists, a qualified person signs", "A job for a predictive model", "Not for AI"], items=[
        dict(text="Turn a supervisor's rough notes into a tidy shift report.", answer=0, why="Easy to check against the notes, and an error does little harm."),
        dict(text="Estimate the chance of a pump failure from two years of sensor readings and dated failures.", answer=2, why="This is an estimate from plant history, not a writing task."),
        dict(text="Confirm that a press brake is locked out before a technician reaches inside.", answer=3, why="Only trained people at the machine, following the approved procedure, can verify this."),
        dict(text="Find conflicts between a design basis and a drawing list before an engineer's review.", answer=1, why="AI can list the conflicts. The engineer decides and stays responsible."),
        dict(text="Write a spreadsheet formula that adds up downtime by reason code.", answer=0, why="The user can test the formula against a total worked out by hand."),
        dict(text="Release a batch of parts that failed inspection because the customer is waiting.", answer=3, why="Release belongs to an authorized person under the quality system."),
        dict(text="Flag scratched panels from camera pictures, using hundreds of labelled examples.", answer=2, why="Sorting good from bad using labelled examples is a predictive model's job."),
        dict(text="Prepare questions about a welding procedure for the welding supervisor to resolve.", answer=1, why="AI can suggest questions. The qualified person answers them and approves the procedure."),
        dict(text="Decide whether a machine can run today with a guard removed.", answer=3, why="A missing guard is a safety matter for people, never a chat question."),
       ])),
  dict(id="aoe-task-value", type="calc", title="What is an AI-assisted task really worth?", after_step=8,
       intro="Work out the net value of an AI-assisted task after review time and rework. The starting numbers are Lynn Creek's shift reports from lesson 5.",
       config=dict(calc="ai_task_value", note="The defaults repeat the worked example in lesson 5. Try the measured values from lesson 13: 14 minutes of review and 5% rework. Time saved has value only when it is put to good use, so treat the dollar figure as the most you can expect.")),
  dict(id="aoe-trial-sim", type="scenario", title="Run the Lynn Creek AI trial", after_step=14,
       intro="You advise Dana, the operations manager at Lynn Creek Fabrication (fictional), through a second, 12-week trial, after the shift reports went well. Make five decisions and watch their effect on risk control and team confidence.",
       config=SCEN),
 ],
 figures=[
  dict(step=1, type="compare", kicker="Two kinds of AI", title="Generative or predictive?", caption="Toggle between the two kinds of AI you will meet at work.",
       config=dict(neutral=True, left=dict(title="Generative AI", points=["Makes drafts, summaries and code", "Needs a clear request and the right documents", "Can invent facts with confidence", "Check it against the source"]),
                   right=dict(title="Predictive AI", points=["Gives a number, a class or an alarm", "Needs clean history from your own plant", "Gives false alarms and misses events", "Check it against what really happened"]))),
  dict(step=4, type="cycle", title="The check-before-use habit", caption="Click each stage. The harm an error could do decides how deep you go.",
       config=dict(center="Check", stages=[
        dict(label="Source", text="Open the manual, log or drawing and find each important fact."),
        dict(label="Numbers", text="Estimate or recalculate, and follow the units."),
        dict(label="Reality", text="Go and look: this machine, this revision, this site."),
        dict(label="Owner", text="A person with the right knowledge approves it."),
        dict(label="Learn", text="Note what was wrong and improve the prompt for next time.")])),
  dict(step=6, type="bars", title="Press brake 2: 30 hours lost in four weeks", caption="Downtime by reason, from the worked example. The first AI summary put hydraulic faults last, because of three entries typed in hours.",
       config=dict(unit="hours", items=[dict(label="Material wait", value=9.5, highlight=True), dict(label="Tool change", value=7, highlight=True), dict(label="Hydraulic fault", value=6, highlight=True),
                                       dict(label="Backgauge", value=3.5), dict(label="No program", value=2.5), dict(label="Other", value=1.5)],
                   note="The top three reasons make up 22.5 of 30 hours, or 75%.")),
  dict(step=9, type="stack", title="What prediction is built on", caption="Click each layer, from the bottom up. Skipping a layer is a common reason for these projects to stall.",
       config=dict(top_label="Predict", layers=[
        dict(label="Safe basics", text="Cleaning, lubrication and fixed-interval service done on time."),
        dict(label="Failure log", text="Every failure dated, with symptom, cause and part replaced."),
        dict(label="Signals", text="Temperature, vibration, pressure or current, recorded for the machines that matter."),
        dict(label="Limits", text="Simple alarm limits that people trust and act on."),
        dict(label="Model", text="An estimate of remaining life, judged on failures caught and false alarms.")])),
  dict(step=12, type="flow", title="A design review with AI help", caption="Click each step. AI works in one step only; people own the rest.",
       config=dict(steps=[
        dict(label="Permission", text="Confirm that the documents may be used in the approved tool."),
        dict(label="AI table", text="AI lists conflicts, gaps and questions, with page numbers."),
        dict(label="Sort", text="The engineer marks each row real, trivial or wrong."),
        dict(label="Review", text="The engineer does the full review from the source documents."),
        dict(label="Sign-off", text="The responsible professional decides, signs and records the checks.")])),
  dict(step=16, type="timeline", title="A 30-day AI trial", caption="Click each phase to see its main actions.",
       config=dict(phases=[
        dict(label="Days 1–7", title="Prepare", items=["Choose one task", "Confirm tool and data", "Time the old way", "Write the prompt"]),
        dict(label="Days 8–14", title="Practise", items=["Do it both ways", "Run the four checks", "Improve the prompt"]),
        dict(label="Days 15–25", title="Use and time", items=["Time the whole job", "Log every error", "Sample the results"]),
        dict(label="Days 26–30", title="Decide", items=["Compare with the baseline", "Keep, change or stop", "Share what you learned"])])),
 ],
 exam=[
  # Module 1
  E("Which pair matches generative AI and predictive AI, in that order?", ["Drafts a report; estimates a failure date", "Estimates demand; writes a summary", "Sorts good and bad parts; raises an alarm", "Reads a sensor; opens a valve"], 0, "Generative AI creates content; predictive AI estimates from past data."),
  E("A technician can check an AI answer quickly, but an error could injure someone. What is the right use?", ["AI may help prepare; a qualified person decides", "AI may decide, because the check is quick to do", "AI may decide if two assistants give the same answer", "Any use is fine if the prompt mentions safety"], 0, "A task that fails the harm test stays with a qualified person."),
  E("A supervisor wants to summarize six months of injury reports with names, using a free public chat account. What is the main problem?", ["Personal information would leave company control", "The file is probably too long to be summarized well", "Free accounts are slower than paid business accounts", "Injury reports must always be summarized by a lawyer"], 0, "Injury records with names are sensitive personal information: red in the colour rule."),
  E("Your company has bought copies of an ISO standard. May staff upload it to the approved AI tool?", ["Only if the licence or ISO permits that use", "Yes, because the company has paid for the document", "Yes, provided that the answers stay inside the company", "Yes, if only the main clauses are uploaded each time"], 0, "ISO's terms do not allow use with AI tools without separate permission."),
  E("What does 'automation bias' mean?", ["Trusting a machine's answer more than you should", "A sensor that always reads slightly too high", "A model trained on data from only one machine", "Preferring manual work over any automated tool"], 0, "People tend to defer to an automated answer, which weakens their own checking."),
  # Module 2
  E("An operator's transcript gives no torque value, but the AI draft of the instruction says 45 N·m. What is the most likely explanation?", ["The AI filled a gap with a guess", "The AI measured the torque from the recording", "The AI found the value in your plant's records", "The operator said it, and you missed it"], 0, "Without a source, the value is invented. Ask the tool to mark gaps instead of filling them."),
  E("A task took 30 minutes. With AI it takes 5 minutes to draft and 12 to check, and 20% of drafts need 15 minutes of rework. What is the net saving per task?", ["10 minutes", "13 minutes", "25 minutes", "18 minutes"], 0, "5 + 12 + 0.20 × 15 = 20 minutes, so 30 − 20 = 10 minutes are saved."),
  E("What is a control total?", ["A total you work out yourself before AI analyses the data", "The largest number of rows that an AI tool will accept", "The final total that the AI tool prints under its table", "A limit on how many hours a machine may be stopped"], 0, "It lets you see at once if rows were lost or misread."),
  E("A machine was planned to run 80 hours and was down for 12 hours. AI reports availability of 87%. What is the correct figure?", ["85%", "87%", "88%", "15%"], 0, "(80 − 12) ÷ 80 = 85%."),
  E("A steel plate is 2 m × 1 m × 10 mm. Using 7.85 kg per m² per mm, which AI answer for its mass should you reject at once?", ["Both 15.7 kg and 1,570 kg", "Only 1,570 kg, since 15.7 kg is close enough", "Only 15.7 kg, since plates are heavy", "157 kg, since it is between the other two"], 0, "2 m² × 10 mm × 7.85 = 157 kg, so both of the others are wrong by a factor of ten."),
  E("Someone gives you an AI-written macro that corrects a stock file. What should you do first?", ["Test it on a copy, including blank and zero cells", "Run it on the live file and look for odd values after", "Ask the AI tool to confirm that the macro is safe", "Run it at night, when nobody else is using the file"], 0, "A test on a copy protects the real data and shows how the macro handles unusual cells."),
  # Module 3
  E("Failures happen on 2 of 500 machine-days. A model catches both and gives false alarms on 5% of the other days. About how many of its alarms are real?", ["2 out of about 27", "2 out of about 5", "2 out of every 2", "25 out of about 27"], 0, "0.05 × 498 is about 25 false alarms, plus 2 real ones, so about 27 alarms in total."),
  E("Which request is best when you want AI to help with a defect?", ["List possible causes and a check to disprove each", "Tell me the root cause and who was responsible", "Write the corrective action report so it can be closed", "Confirm that the new material supplier is to blame"], 0, "It gives you tests to run. The others ask for a verdict without evidence."),
  E("The specification is 20.0 ± 0.3 mm, the average is 20.15 mm and the standard deviation is 0.05 mm. What is Cpk?", ["1.0", "2.0", "3.0", "0.5"], 0, "(20.3 − 20.15) ÷ (3 × 0.05) = 1.0. Cp would be 2.0, which hides the off-centre average."),
  E("A camera inspection model worked well last month. New lamps were installed on Monday, and good parts are now being rejected. What should you check first?", ["The reject limit, under the new lighting", "Whether operators have started making more defects", "Whether a chat assistant would do the job better", "The price of a camera with a higher resolution"], 0, "Lighting changes can upset camera models. Restore the old lighting if you can. If not, reset the limit with known good and known bad parts, so that defects do not start to escape."),
  E("Over the same six weeks, a simple average had a mean absolute error of 5.0 units and an AI forecast had 5.2. What should the planner do?", ["Keep the simple average for now", "Switch to AI, because it will learn over time", "Average the two errors and report 5.1 units", "Switch to AI, because 5.2 is the higher score"], 0, "A lower error is better, so the AI forecast has not beaten the free method."),
  E("Under the 2024 Engineers and Geoscientists BC advisory, who is responsible for engineering work that AI helped to produce?", ["The registrant who takes responsibility for the work", "The company that developed and sold the AI tool", "The client, once told in writing that AI was used", "Nobody, if the tool's version number was recorded"], 0, "Professional responsibility stays with the registrant."),
  # Module 4
  E("Staff say AI saves them half their time. Timing sheets show 10% less time, including checking. Which figure should go in the report?", ["10%, with a note on how it was timed", "50%, because the users know their own work best", "30%, as a fair average of the two figures", "Neither, because AI benefits cannot be measured"], 0, "Measured time for the whole job is the honest figure; felt savings are often larger."),
  E("A manager doubles the number of AI drafts and gives reviewers no extra time. Errors reach the floor. Who shares responsibility?", ["The manager, for removing the time to check", "Only the AI vendor, for selling a poor tool", "Only the operators who followed the documents", "Nobody, since errors are normal with a new tool"], 0, "Managers answer for giving people the time and conditions to check."),
  E("Before a 30-day trial starts, which three things should be written down?", ["Baseline, target and a stop rule", "Vendor, price and contract length", "Budget, launch date and user names", "Every future use, ranked by value"], 0, "Without them, there is nothing to compare with and no agreed reason to stop."),
 ],
)

if __name__ == "__main__":
    write(course, "ai-operations-engineering", __file__, lengths=True, shuffle_seed=1206, links=True)
