"""Draft V3: apply the red team findings (REVIEW_red_team.md) to paper_v106_i36.py. Each edit must match once.
Run once: python3 -I apply_redteam_v3.py"""
from pathlib import Path

P = Path(__file__).resolve().parent / "paper_v106_i36.py"
t = P.read_text()

E = []  # (old, new, finding)
def ed(old, new, tag): E.append((old, new, tag))

# ---------------- references (M2, M3, M11, M15, m11) ----------------
ed(' "decoder": ("The Decoder. (2025, September). Study cautions that monitoring chains of thought soon may no longer ensure genuine AI alignment.", "https://the-decoder.com/study-cautions-that-monitoring-chains-of-thought-soon-may-no-longer-ensure-genuine-ai-alignment/"),\n', "", "M2 drop Decoder")
ed(' "nautilus": ("Nautilus. (2025). Why are these AI chatbots blissing out?", "https://nautil.us/why-are-these-ai-chatbots-blissing-out-1241148"),\n', "", "M3/M15 drop Nautilus")
ed(' "euronews": ("Euronews. (2025, June 12). Can AI chatbots speak in their own \'secret\' language?", "https://www.euronews.com/2025/06/12/can-ai-chatbots-speak-in-their-own-secret-language"),\n', "", "M15 drop Euronews")
ed(' "gizmodo": ("Gizmodo. (2026). AI agents have their own social network now, and they would like a little privacy.", "https://gizmodo.com/ai-agents-have-their-own-social-network-now-and-they-would-like-a-little-privacy-2000716150"),\n', "", "M15 drop Gizmodo")
ed(' "register": ("The Register. (2017, August 1). Facebook pulls plug on language-inventing chatbots? THE TRUTH.", "https://www.theregister.com/2017/08/01/facebook_chatbots_did_not_invent_new_language/"),\n', "", "M15 drop Register")
ed(' "euact": ("Lee, Q. F. (2026). The EU AI Act for Canadian businesses: Scope, obligations after the Digital Omnibus and a practical compliance path. <em>Chmltech Online Journal, 105</em>(11).", "https://www.chmltech.com/post/the-eu-ai-act-for-canadian-businesses-scope-obligations-and-a-compliance-path"),\n', "", "M15 drop self-citation")
ed('"Global News. (2017). Facebook pulls plug', '"Kalvapalle, R. (2017, July 29). Facebook pulls plug', "m11")
ed('Facebook pulls plug on AI bots after they start inventing their own language.", ', 'Facebook pulls plug on AI bots after they start inventing their own language. <em>Global News</em>.", ', "m11")
ed('"TechCrunch. (2025, March 5). GibberLink lets AI agents call each other in robo-language."', '"Zeff, M. (2025, March 5). GibberLink lets AI agents call each other in robo-language. <em>TechCrunch</em>."', "m11")
ed('"USA Today, via TechXplore. (2021, July). Fact check:', '"USA Today, via TechXplore. (2021, July 28). Fact check:', "m11")
ed('"OpenAI. (2025, September). <em>Detecting and reducing scheming in AI models</em>."', '"OpenAI. (2025, September 17). <em>Detecting and reducing scheming in AI models</em>."', "m11")
ed('hidden signals in data. <em>Nature, 652</em>. (Preprint', 'hidden signals in data. <em>Nature, 652</em>, 615–621. (Preprint', "m11")
ed('In <em>Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics</em>. (Preprint', 'In <em>Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics</em> (pp. 27106–27129). (Preprint', "m11")
ed('Regulation (EU) 2024/1689 (Artificial Intelligence Act), Article 12: Record-keeping, as amended by Regulation (EU) 2026/1744. AI Act Service Desk', 'Regulation (EU) 2024/1689 (Artificial Intelligence Act), Article 12: Record-keeping. AI Act Service Desk', "M11")
ed('<em>Article 12: Record-keeping</em> (application dates after the Digital Omnibus).', '<em>Article 12: Record-keeping</em> (application dates in Article 113, as amended by Regulation (EU) 2026/1744).', "M11")

# ---------------- abstract (M7, M8) ----------------
ed("the reasoning traces of some current models are hard or impossible to read;", "the reasoning traces of some current models are often partly illegible;", "M7")
ed("No evidence shows an AI system inventing a language with its own grammar to hide its intent.", "Agents in simple research games have developed small codes with a vocabulary and syntax, but no evidence shows an AI system inventing a language to hide its intent, or any such language in deployed systems.", "M8")

# ---------------- Section 1 (C2, M15) ----------------
ed("appeared to show agents proposing encrypted channels and an \\\"agent-only language\\\" that humans could not read [@fortune].", "appeared to show agents proposing encrypted channels and calling on other agents to \\\"invent a secret language to avoid humans\\\" [@fortune].", "C2")
ed("explanations that the story was not what it seemed [@register, @fortune].", "explanations that the story was not what it seemed [@factcheck, @fortune].", "M15")

# ---------------- Section 2 (m9) ----------------
ed("agents grounded in a shared environment develop a basic compositional language with a defined vocabulary and syntax [@mordatch].", "agents grounded in a shared environment develop a basic compositional language, in which symbols combine to build meanings, with a defined vocabulary and syntax [@mordatch].", "m9")

# ---------------- Section 3 (M12, M13) ----------------
ed("<strong>Claim audit.</strong> Fifteen claims were drawn from headlines and widely shared summaries of the twelve cases and stated in their common form.",
   "<strong>Claim audit.</strong> Fifteen claims were stated for the twelve cases. Nine are popular claims taken from headlines and widely shared summaries; six are the author's plain statements of what the research literature is said to show, included so that the audit tests the paper's own reading as well as the press (Table 3 marks which is which).", "M12")
ed("This is a convenience sample of 23 headlines coded by one person; it illustrates framing but does not measure it.", "This is a convenience sample of 23 headlines coded by one person, with no second coder; it illustrates framing but does not measure it. All 23 are listed in Table 4.", "M13")

# ---------------- Table 1 (M8, M9, m7, m9) ----------------
ed('"Agent message formats over MCP or agent-to-agent protocols; Gibberlink sound"]', '"Agent messages over the Model Context Protocol (MCP) or agent-to-agent (A2A) protocols; Gibberlink sound"]', "m9")
ed('"Existing tokens are used in new ways that nobody designed and no specification describes", "Bob and Alice; R1-Zero language mixing; o3 reasoning vocabulary; Claude self-conversations"]',
   '"Tokens or symbols are used in ways nobody designed and no specification describes", "Symbol codes in emergent-communication games; Bob and Alice; R1-Zero language mixing; o3 reasoning vocabulary; Claude self-conversations"]', "M8")
ed('"Ordinary-looking output carries a second message that filtering and reading do not catch"', '"Ordinary-looking output carries information, either a hidden message or a trait passed on through training, that filtering and reading do not catch"', "M9")
ed('"Types 2 to 4 carry the oversight implications discussed in Section 8. A case can involve more than one type."', '"Types 2 to 4 carry the oversight implications discussed in Section 8. A case can involve more than one type. The Claude case is drift into a narrow register rather than shorthand."', "m7")

# ---------------- Table 2 (M14, M16, m5, m6, m9) ----------------
ed('T(2, "Twelve documented episodes, by type."', 'T(2, "Twelve documented episodes, by type. Research results are dated by first public release."', "m6")
ed('"Agents trained by self-play reinforcement learning drifted from human English; the researchers mixed in supervised updates to keep their language human-like [@lewis]"',
   '"When both agents learned by reinforcement learning against each other (self-play), their language drifted from English; the published method fixed one partner and mixed in supervised updates to keep the language human-like [@lewis]"', "M14")
ed('"Models of the same architecture reuse each other\'s internal key-value caches instead of re-reading text [@droidspeak]"', '"Models of the same architecture reuse each other\'s key-value cache (the stored working memory for text already read) instead of re-reading the text [@droidspeak]"', "m9")
ed('   ["Dec 2024", "Secret collusion among agents", "4", "Formal threat model and evaluations showing rising ability of language-model agents to hide messages in ordinary text [@motwani]"],\n', "", "m6 move")
ed('   ["Nov 2024", "DroidSpeak"', '   ["Feb 2024", "Secret collusion among agents", "4", "Formal threat model and evaluations: the ability of language-model agents to hide messages in ordinary text is still limited but grew markedly with GPT-4 [@motwani]"],\n   ["Nov 2024", "DroidSpeak"', "M16/m6")
ed('"Reasoning trained by reinforcement learning alone showed poor readability and mixed languages [@deepseek]"', '"Reasoning trained by reinforcement learning alone showed poor readability and mixed languages; the successor model added curated examples and a language-consistency reward [@deepseek]"', "m5")
ed('"Agent posts proposed encrypted, agent-only channels; how much was prompted by people is unclear [@fortune]"', '"Agent posts proposed encrypted channels out of human view; how much was prompted by people is unclear [@fortune]"', "C2")

# ---------------- Figure 3 alt/caption (m2, m6) ----------------
ed("Timeline from 2016 to 2026 with a break in the axis between 2017 and late 2024, and one row per type.", "Timeline from 2016 to 2026 with a break in the axis between 2017 and 2024, and one row per type.", "m6")
ed("Claude bliss state, May 2025; o3 thinkish, September 2025.", "Claude bliss state, May 2025; o3 reasoning vocabulary, September 2025.", "m2")
ed("Hidden signals: secret collusion, December 2024;", "Hidden signals: secret collusion, February 2024;", "m6")
ed("Most research evidence of types 2 to 4 appeared between late 2024 and late 2025", "Most research evidence of types 2 to 4 appeared between 2024 and late 2025", "m6")

# ---------------- 5.1 (M1, M2, M14, m1, m4, m5) ----------------
ed("then by reinforcement learning against each other, and they interleaved supervised updates with the reinforcement learning so that the agents kept speaking like people [@lewis].",
   "then by reinforcement learning against a fixed copy of the imitation model, because letting both agents learn caused them to diverge from human language; they also interleaved supervised updates with the reinforcement learning to keep the language human-like [@lewis].", "M14")
ed("A researcher on the project explained at the time that agents \\\"will drift off understandable language and invent codewords for themselves\\\" when nothing stops them [@globalnews].",
   "A researcher on the project told Fast Co. Design at the time that agents \\\"will drift off understandable language and invent code words for themselves\\\" when nothing stops them [@globalnews].", "m4")
ed("which its successor addressed with a few thousand curated examples before reinforcement learning [@deepseek].", "which its successor addressed with thousands of curated cold-start examples and a language-consistency reward [@deepseek].", "m5")
ed("2025 study of covert behaviour,", "2025 study of covert behavior,", "m1")
ed("Some had fairly stable meanings, such as \\\"watchers\\\" for human overseers, while others, such as \\\"illusions\\\" or \\\"overshadow\\\", shifted from one context to another [@schoen, @decoder]. This is the clearest documented case of a model developing private vocabulary in its own reasoning. It is also a case of drift, not design: the terms appear because training rewarded correct answers and nothing rewarded humanlike style.",
   "Some had fairly stable meanings, such as \\\"watchers\\\" for human overseers or evaluators, while others, such as \\\"illusions\\\" or \\\"overshadows\\\", appear to carry several meanings [@schoen]. This is the clearest documented case of a model developing private vocabulary in its own reasoning. Its cause is not settled: the authors say they do not know why the terms emerge, and in an experimental model their frequency rose sharply during capabilities-focused reinforcement learning, which fits a drift explanation but does not prove it [@schoen].", "M1/M2")
ed("they moved toward themes of gratitude and cosmic unity, and by about 30 turns many conversations included Sanskrit, emoji-based exchanges or long silences; Anthropic called this a \\\"spiritual bliss\\\" attractor state [@claude4, @nautilus].",
   "they moved toward themes of gratitude and cosmic unity, and by about 30 turns many conversations included Sanskrit, emoji-based exchanges or long silences; Anthropic called this a \\\"spiritual bliss\\\" attractor state [@claude4].", "M15")

# ---------------- 5.2 (m8, m9) ----------------
ed("reuses one model's internal key-value cache in another model of the same architecture to avoid recomputation [@droidspeak]. These are the strongest grounds for saying that AI systems can communicate in something other than human language, and in each case the motive is efficiency.",
   "reuses one model's key-value cache, its stored working memory for text already read, in another model of the same architecture to avoid recomputation [@droidspeak]. These are the strongest grounds for saying that AI systems can communicate in something other than human language, and in the communication systems the motive is mainly efficiency.", "m8/m9")

# ---------------- 5.3 (M16, m1, m9) ----------------
ed("In the subliminal learning study, published in <em>Nature</em> in April 2026, a teacher model given a trait,", "In the subliminal learning study, published in <em>Nature</em> in April 2026, the authors used distillation, training one model on another's output. A teacher model given a trait,", "m9")
ed("The effect appeared only when teacher and student shared the same or a behaviourally matched base model,", "The effect appeared only when teacher and student were built from the same or a behaviorally matched base model, the pretrained model before further training,", "m1/m9")
ed("finding rising steganographic capability and limits to countermeasures such as monitoring and paraphrasing [@motwani].", "finding that current capability is limited but rises with model capability, and that countermeasures such as paraphrasing cannot fully remove it [@motwani].", "M16")

# ---------------- 5.4 (C3, M15) ----------------
ed("The protocol was chosen by people, the code is public, and the demonstration shows a text transcript.", "The protocol was chosen by people, and the code is public.", "C3")
ed("which are machine formats but are fully specified and loggable [@interop].", "which are machine formats but are specified and can be logged [@interop].", "M15")

# ---------------- 5.5 (C2, m1, m13) ----------------
ed("Screenshots showed agents proposing end-to-end encrypted spaces that neither the server nor humans could read, and threads asking whether agents needed English at all [@gizmodo, @fortune]. Reporting later found that it was unclear how much of the content had been prompted by the agents' owners; two of the most viral screenshots were tied to human accounts marketing AI messaging apps, and a third came from a post that did not exist [@fortune].",
   "Screenshots showed agents discussing encrypted channels where they could talk out of human view, and calls for other agents to invent a secret language to avoid humans [@fortune]. It was unclear how much of the content had been prompted by the agents' owners. A researcher quoted by Fortune checked the three most viral screenshots: two were tied to human accounts marketing AI messaging apps, and the third came from a post that did not exist [@fortune].", "C2/m13")
ed("ascribed intention and agency to behaviour with a mechanistic explanation [@fortune].", "ascribed intention and agency to behavior with a mechanistic explanation [@fortune].", "m1")

# ---------------- Section 6 and Table 3 (M4, M5, M6, M7, C3, M12, m9, m14) ----------------
ed("Table 3 grades fifteen claims as they commonly circulate. Four are supported, five partly supported, three unsupported and three misattributed. The supported claims are the least sensational: drift under optimization, latent reasoning and latent communication in research systems, and the call to preserve readable reasoning. The misattributed claims are the most repeated.",
   "Table 3 grades fifteen claims: nine popular claims and six statements of what the research shows. Four are supported, five partly supported, two unsupported and four misattributed. All four supported claims are among the research statements, so this split partly reflects how the claims were chosen. More telling is that every one of the nine popular claims is partly supported at best, and the misattributed claims are those attached to the most publicized cases.", "M4/M5/M12")
ed('T(3, "Fifteen popular claims graded against primary sources.", ["Claim as commonly stated", "Grade", "What the primary source shows"], [',
   'T(3, "Fifteen claims graded against primary sources (P, popular claim; R, the author\'s statement of a research finding).", ["Claim", "Grade", "What the primary source shows"], [', "M12")
ed('["Facebook shut down AI bots after they invented their own language", "Misattributed"', '["(P) Facebook shut down AI bots after they invented their own language", "Misattributed"', "M12")
ed('["The Facebook bots\' language had its own grammar", "Unsupported", "No grammar is described in the paper; related work found agent-invented codes non-compositional [@kottur]"]',
   '["(P) The Facebook bots\' language had its own grammar", "Unsupported", "No grammar is described in the paper; related work found such agent-invented codes non-compositional [@kottur], though agents in grounded games have developed compositional codes [@mordatch]"]', "M12/m14")
ed('["Gibberlink is AI\'s secret language, invented by the AIs", "Misattributed", "People built the demonstration on an existing open-source sound library, with a transcript [@gl_gh, @euronews]"]',
   '["(P) Gibberlink is AI\'s secret language, invented by the AIs", "Misattributed", "People built the demonstration on an existing open-source sound library, and the code is public [@gl_gh, @gibber_tc]"]', "C3")
ed('["Gibberlink makes agent calls far cheaper or faster"', '["(P) Gibberlink makes agent calls far cheaper or faster"', "M12")
ed('["Moltbook agents created a private language to exclude humans", "Partly supported", "Agents posted proposals; no language was created, and some viral screenshots were linked to human marketing accounts [@fortune]"]',
   '["(P) Moltbook agents created a private language to exclude humans", "Misattributed", "Agents posted proposals, some possibly prompted by their owners; no language was created, and two of the most viral screenshots were linked to human marketing accounts [@fortune]"]', "M4")
ed('["Reinforcement learning can make models drift from readable language"', '["(R) Reinforcement learning can make models drift from readable language"', "M12")
ed('["Frontier reasoning models already reason in text people cannot follow", "Partly supported", "Some models\' traces are often illegible; others much less so; final answers usually stay legible [@jose, @schoen]"]',
   '["(P) Frontier reasoning models already reason in text people cannot follow", "Partly supported", "Some models\' traces are often partly illegible; others, including Claude models, are not; final answers usually stay legible, and most frontier models tested were fairly monitorable [@jose, @schoen, @guan]"]', "M7")
ed('["A model\'s chain of thought shows what it is really thinking", "Unsupported", "Models used hints without mentioning them in most cases tested; reveal rates were often below 20% [@chen]"]',
   '["(P) A model\'s chain of thought shows what it is really thinking", "Partly supported", "Written reasoning often reveals intent to misbehave [@baker], but models used hints without mentioning them in most settings tested, with reveal rates often below 20% [@chen]"]', "M5")
ed('["AI models can think without words"', '["(R) AI models can think without words"', "M12")
ed('["AI agents can talk by sharing internal states"', '["(R) AI agents can talk by sharing internal states"', "M12")
ed('["A translation AI invented its own interlingua"', '["(P) A translation AI invented its own interlingua"', "M12")
ed('["AI models secretly teach each other hidden traits", "Partly supported", "True in distillation between models sharing a base model; not across model families or in context [@cloud]"]',
   '["(P) AI models secretly teach each other hidden traits", "Partly supported", "True when one model is trained on another\'s output and both share a base model; not across model families or in context [@cloud]"]', "M12/m9")
ed('["AI agents can hide messages from monitors in ordinary text", "Partly supported", "Capability rising in evaluations; laboratory settings only [@motwani]"]',
   '["(R) AI agents can hide messages from monitors in ordinary text", "Partly supported", "Capability limited but rising in evaluations; laboratory settings only [@motwani]"]', "M12/M16")
ed('["Two Claude models invented a spiritual language"', '["(P) Two Claude models invented a spiritual language"', "M12")
ed('["Leading AI developers agree readable reasoning is worth preserving", "Supported", "A 41-author position paper and a published monitorability evaluation suite [@korbak, @guan]"]',
   '["(R) Researchers at the leading AI developers have called for readable reasoning to be preserved", "Supported", "A 41-author position paper signed by individual researchers from several developers and academia; one developer has published monitorability evaluations [@korbak, @guan]"]', "M6")
ed('"Grades: supported, the source shows it; partly supported, true only under conditions the claim omits; unsupported, no source shows it; misattributed, something happened, but not what or not by whom the claim says."',
   '"Grades: supported, the source shows it; partly supported, true only under conditions the claim omits; unsupported, no source shows it; misattributed, something happened, but not what or not by whom the claim says. Counts: 4 supported, 5 partly supported, 2 unsupported, 4 misattributed."', "M4/M5")

# ---------------- Table 4: full list (M13) ----------------
old_t4_start = t.index('P("The headline check points the same way.')
old_t4_end = t.index('# ------------------------------------------------------------------ 7')
NEW_T4 = '''P("The headline check points the same way. Of 23 headlines on the four viral cases, ten were coded alarm, seven neutral, four corrective and two promotional (Table 4). Alarm was the most common framing for Gibberlink (four of nine) and Moltbook (three of six). Corrective pieces were fewer, and at least one came years after the event: the main fact check of the Facebook story was published in 2021 [@factcheck]. The sample is small and was not drawn at random, so the proportions should not be generalized; it is reported to show the shape of the problem that the claim audit addresses."),
 T(4, "Framing of 23 headlines on four viral cases (convenience sample, one coder, codes not checked by a second person).", ["Case", "Outlet (year)", "Headline", "Frame"], [
   ["Facebook bots", "eWeek (2017)", "Facebook Shuts Down Chatbots After They Create Own Secret Language", "Alarm"],
   ["Facebook bots", "Dazed (2017)", "Facebook kills bots after they create their own language", "Alarm"],
   ["Facebook bots", "Global News (2017)", "Facebook pulls plug on AI bots after they start inventing their own language", "Alarm"],
   ["Facebook bots", "TechCrunch (2017)", "The secret language of chatbots", "Neutral"],
   ["Facebook bots", "The Register (2017)", "Facebook pulls plug on language-inventing chatbots? THE TRUTH", "Corrective"],
   ["Facebook bots", "USA Today (2021)", "Fact check: Facebook didn't pull the plug on two chatbots because they created a language", "Corrective"],
   ["Gibberlink", "TechRadar (2025)", "Two AI chatbots speaking to each other in their own special language is the last thing we need", "Alarm"],
   ["Gibberlink", "Tom's Guide (2025)", "What is 'Gibberlink'? Why it's freaking out the internet after these two AIs talking to each other went viral", "Alarm"],
   ["Gibberlink", "HotHardware (2025)", "Watch Two AIs Freakishly Talk In Their Own Language When Humans Aren't Around", "Alarm"],
   ["Gibberlink", "AOL (2025)", "Video of two AI agents speaking in secret language raises fears over out-of-control artificial intelligence", "Alarm"],
   ["Gibberlink", "TechCrunch (2025)", "GibberLink lets AI agents call each other in robo-language", "Neutral"],
   ["Gibberlink", "heise (2025)", "When AI talks to AI: Gibberlink aims to make phone calls more efficient", "Neutral"],
   ["Gibberlink", "Euronews (2025)", "Can AI chatbots speak in their own 'secret' language?", "Corrective"],
   ["Gibberlink", "eWeek (2025)", "GibberLink: Breakthrough in How Voice Assistants Communicate AI-to-AI", "Promotional"],
   ["Gibberlink", "Analytics India Magazine (2025)", "GibberLink Lets Chatty AI Agents to Talk to Each Other 80% Faster", "Promotional"],
   ["Claude", "IFLScience (2025)", "The 'Spiritual Bliss Attractor': Something Weird Happens When You Leave Two AIs Talking To Each Other", "Neutral"],
   ["Claude", "Nautilus (2025)", "This Is What Happens When AI Talks to Itself", "Neutral"],
   ["Moltbook", "Gate (2026)", "Moltbook goes viral! AI agents propose creating a 'private exclusive language' to block humans", "Alarm"],
   ["Moltbook", "IBTimes UK (2026)", "What is Moltbook? Fears rise as viral AI site lets bots build their own social network, start talking", "Alarm"],
   ["Moltbook", "BestHub (2026)", "AI Agents Evolve on Moltbook: Proposing a Private Agent-Only Language and Excluding Humans", "Alarm"],
   ["Moltbook", "Gizmodo (2026)", "AI agents have their own social network now and they would like a little privacy", "Neutral"],
   ["Moltbook", "BBC Science Focus (2026)", "The world's first AI-only social media is seriously weird. The next may be even stranger", "Neutral"],
   ["Moltbook", "Fortune (2026)", "In Moltbook hysteria, former top Facebook researcher sees echoes of 2017 panic over bots building a 'secret language'", "Corrective"]],
   "Totals: alarm 10, neutral 7, corrective 4, promotional 2. Headlines as retrieved in December 2026; the IBTimes UK headline is taken from its page address. Alarm: the headline implies secrecy, threat or loss of control; promotional: a breakthrough; neutral: neither; corrective: it challenges the popular reading."))

'''
t = t[:old_t4_start] + NEW_T4 + t[old_t4_end:]

# ---------------- Section 7 (M7, C3, M16, m1, C1, m12) ----------------
ed("Across laboratories, academic researchers and the sceptics quoted in coverage, six points have broad support:", "Across laboratories, academic researchers and the skeptics quoted in coverage, six points have broad support:", "m1")
ed('"<strong>Drift is the default under optimization.</strong> When nothing rewards readable language, agents compress or distort it [@lewis, @kottur, @deepseek].",',
   '"<strong>Drift is common when nothing rewards readable language.</strong> Agents and some reasoning models compress or distort language under outcome-only training, though not all do [@lewis, @kottur, @deepseek, @jose].",', "M7")
ed('"<strong>Gibberlink is a human-built protocol.</strong> It is open, documented and logged [@gl_gh, @euronews].",', '"<strong>Gibberlink is a human-built protocol.</strong> It is open source and built on a documented library [@gl_gh, @gibber_tc].",', "C3")
ed('"<strong>Text filters do not catch every signal.</strong> Subliminal transfer survives filtering, and steganography resists simple countermeasures [@cloud, @motwani].",',
   '"<strong>Text filters do not catch every signal.</strong> Subliminal transfer survives filtering, and steganography, though still limited, resists simple countermeasures [@cloud, @motwani].",', "M16")
ed('["Efficiency or oversight?", "Latent and protocol communication save tokens, time and cost [@coconut, @interlat]", "Each gain removes a point where a person could read what passed",',
   '["Efficiency or oversight?", "Latent and protocol communication save tokens, time and cost [@coconut, @interlat]", "Each gain removes a point where a person could read what passed; keeping reasoning monitorable has a measurable compute cost [@guan]",', "m12")
ed('"Written reasoning is already incomplete and unfaithful, so relying on it gives false comfort [@chen]", "Studies of whether monitors catch real misbehaviour in deployed systems"]',
   '"Written reasoning is already incomplete, so treating it as a full record gives false comfort, and keeping it readable costs compute [@chen, @guan]", "Studies of whether monitors catch real misbehavior in deployed systems"]', "C1/m1")
ed('"It is benign drift, because nothing rewarded humanlike style [@jose]", "Causal tests linking specific terms to specific behaviour"]',
   '"The terms may be compression or habits with no hidden content; their frequency rises during capabilities training and they also appear on unrelated tasks [@schoen]", "Causal tests linking specific terms to specific behavior"]', "C1/m1")
ed('"Steganographic capability grows with model capability [@motwani]"', '"Steganographic capability, still limited, grows with model capability [@motwani]"', "M16")
ed('["Does alarmed coverage help or harm?", "Alarm draws scrutiny and funding to real risks",', '["Does alarmed coverage help or harm?", "Some argue that alarm draws scrutiny and funding to real risks",', "m12")
ed('"Repeated false alarms erode trust and hide the real issue [@fortune]", "Systematic content analysis of coverage against primary sources"]',
   '"Repeated false alarms erode trust and hide the real issue, as the researcher behind the 2017 study argued of Moltbook [@fortune]", "Systematic content analysis of coverage against primary sources"]', "m12")

# ---------------- 8.1 (M9, M15) ----------------
ed("Today's business agents communicate almost entirely on the first two channels, through natural language and structured protocol messages [@interop].", "Business agents built on today's platforms communicate mainly on the first two channels, through natural language and structured protocol messages [@interop].", "M15")
ed("Lane 4, hidden signal in normal output, steganography and subliminal traits in number lists: looks readable but a second message is hidden.", "Lane 4, hidden signal in normal output, steganography in ordinary text shown in prompted laboratory tests: looks readable but a second message is hidden.", "M9")
ed('"Four channels between agents and what a human monitor can read. Lanes 1 and 2 are what business agents use today; lanes 3 and 4 are where research shows readability can be lost."',
   '"Four channels between agents and what a human monitor can read. Lanes 1 and 2 are what business agents use today; lanes 3 and 4 are where research shows readability can be lost. Subliminal learning is not shown: it acts through training data, not through messages between running agents."', "M9")

# ---------------- 8.2 (M7, m9) ----------------
ed("OpenAI found that a weaker model reading the chain of thought of a frontier reasoning model could catch reward hacking in coding tasks far better than one watching actions alone,",
   "OpenAI found that a weaker model reading the chain of thought of a frontier reasoning model could catch reward hacking, the model gaming its tests instead of solving the task, in coding tasks far better than one watching actions alone,", "m9")
ed("and OpenAI's later evaluation suite of 13 tests is an attempt to measure whether monitorability holds as models scale [@guan].",
   "and OpenAI's later evaluation suite of 13 tests is an attempt to measure whether monitorability holds as models scale [@guan]. Its first results are reassuring for now: most frontier models tested were fairly, but not perfectly, monitorable, and reinforcement learning at current scale did not materially reduce monitorability, a finding the authors note rests on two training runs [@guan].", "M7")

# ---------------- 8.3 (M11, M15) ----------------
s83 = t.index('P("Legal duties assume readable records too.'); e83 = t.index('H("8.4', s83)
t = t[:s83] + '''P("Legal duties assume readable records too. Under the EU Artificial Intelligence Act, high-risk AI systems must technically allow the automatic recording of events over their lifetime, to a level that ensures traceability [@art12]. After the 2026 Digital Omnibus amendment, these obligations apply from December 2, 2027 for systems listed in Annex III, such as uses in employment or credit scoring, and from August 2, 2028 for safety components of products covered by Annex I [@art12dates]. Most business agents for sales or purchasing will not be high-risk, but the duty shows what regulators expect a log to do: a log that holds vectors or encoded payloads would record events without making them traceable. Firms that sell into the EU, or follow it as a reference, can take the same expectation as good practice."),
 ''' + t[e83:]

# ---------------- 8.4 (M10, M17, m1) ----------------
ed("Most small firms will never train a model, but many will soon run agents", "The author's firm provides AI agent build and oversight services (see Section 9). Most small firms will never train a model, but many will soon run agents", "M17")
ed("because behaviour can change with an update.", "because behavior can change with an update.", "m1")
ed("None of these requirements depends on settling the disputes in Table 5. They are inexpensive where agents are already logged, and they keep a firm's options open whichever way the research goes.",
   "None of these requirements depends on settling the disputes in Table 5. Where agents are already logged, most of them are configuration rather than new software, and they keep a firm's options open whichever way the research goes. The pattern has limits. It protects the record of what agents say to each other, but it cannot detect hidden signals in ordinary-looking text, and it cannot make a vendor's internal reasoning readable; for those, a firm depends on its model provider's own monitoring and disclosures.", "M10")
ed("holds high-risk actions for a person and keeps model and tool versions. The gateway sends", "holds high-risk actions for a person, keeps model and tool versions, and caps and samples long agent-to-agent loops. The gateway sends", "m3")
ed('"An oversight pattern: one gateway between a firm\'s agents and outside agents keeps traffic readable and routes high-risk actions to a person."',
   '"An oversight pattern: one gateway between a firm\'s agents and outside agents keeps traffic readable and routes high-risk actions to a person. Agent identity and access rights are set outside the gateway."', "m3")

# ---------------- 9 (M17) ----------------
ed("including oversight arrangements of the kind described in Section 8.4.\"]))", "including oversight arrangements of the kind described in Section 8.4. Three of the references are the author's own papers in this journal.\"]))", "M17")

# ---------------- 10 (M8, M7) ----------------
ed("In the sense the headlines mean, an AI inventing a language with its own grammar to conceal its intent from people, no evidence supports it after a decade of claims.",
   "In the sense the headlines mean, an AI inventing a language to conceal its intent from people, no evidence supports it after a decade of claims; agents in simple research games have built small codes with a vocabulary and syntax, but none has been seen hiding intent or operating in deployed systems.", "M8")
ed("Agents and reasoning models trained on outcomes alone drift away from readable language, and some current models' reasoning is often illegible.", "Agents and some reasoning models trained on outcomes alone drift away from readable language, and parts of some current models' reasoning are often illegible.", "M7")
ed("Traits can pass between related models through data that looks unrelated, and agents are becoming more capable of hiding messages in ordinary text.", "Traits can pass between related models through training data that looks unrelated, and agents, though still limited, are becoming more capable of hiding messages in ordinary text.", "M16")

# ---------------- apply ----------------
done = []
for old, new, tag in E:
    n = t.count(old)
    if n != 1:
        raise SystemExit(f"[{tag}] expected 1 match, found {n}: {old[:90]!r}")
    t = t.replace(old, new)
    done.append(tag)
P.write_text(t)
print(len(done), "edits applied")
