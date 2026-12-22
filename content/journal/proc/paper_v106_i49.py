"""Vol. 106, Issue 49: The Forward Deployed Engineer. Published Dec 22 2026 as Draft V2; V2.1 the same day (reference check and red team fixes; see models/fde/REVIEW_*.md and README_paper.md).
Data and script: models/fde/. Figures: ../figure-scripts/fde_figs.py. Build: python3 -I content/journal/proc/build.py paper_v106_i49"""
SLUG = "the-forward-deployed-engineer-how-to-become-one-and-how-to-hire-one"
PUBLISHED = "2026-12-22"
DIVISION = "Division of Artificial Intelligence and Machine Learning"
META = dict(volume=106, issue=49,
    title="The Forward Deployed Engineer: How to Become One and How to Hire One, with Evidence from 319 Job Openings",
    short_title="The Forward Deployed Engineer: Becoming and Hiring",
    meta="How to become a forward deployed engineer and how to hire a qualified one: skills, pay and travel from 319 live openings, a roadmap, a scorecard and Canadian rules.",
    keywords=["forward deployed engineer", "applied AI", "AI deployment", "engineering careers", "personnel selection", "structured interviews", "small and medium-sized enterprises", "Canada"])
DOWNLOADS = [{"file": "fde_postings_v106_i49.zip", "label": "Job-opening data and code", "note": "The 159 coded job descriptions behind Figures 2 and 3 (CSV, with links to each opening) and the Python script that collects and codes them"}]
ABSTRACT = ("Forward deployed engineers (FDEs) build and run software inside a customer's own operations, and AI vendors now recruit them in large numbers. "
 "Advice on the role is plentiful, but much of it repeats a few unverified figures. This paper asks what the job requires, how an engineer can qualify for it and how an employer can tell who is qualified. "
 "It analyzes 319 live FDE openings at 56 employers, mostly US AI and software firms chosen by the author, collected from public job-board feeds on December 22, 2026, and combines them with research on personnel selection and with Canadian rules on hiring. "
 "Of the 146 descriptions with a candidate section, 69% named Python, 55% communication and 47% an AI skill, but only 23% named AI evaluation. The median minimum experience was five years, nearly half of the descriptions that gave a travel figure went to 50% or more, and the median midpoint of advertised US pay was US$215,000. "
 "For candidates, the paper offers a competency model and a staged roadmap, including a route for process and manufacturing engineers. For employers, it offers a test of whether an FDE is needed, a selection process built on structured interviews and a work sample, and a weighted scorecard. "
 "In British Columbia, Ontario and Quebec the word \"engineer\" in the title needs particular care. The author found no controlled study showing that FDEs improve results, so employers should measure their own.")
REFS = {
 "palantir": ("Palantir. (n.d.). Dev versus Delta: Demystifying engineering roles at Palantir. <em>Palantir Blog</em>. Retrieved December 22, 2026.", "https://blog.palantir.com/dev-versus-delta-demystifying-engineering-roles-at-palantir-ad44c2a6e87"),
 "titles": ("Hollands, T. (2026, January 27). <em>Forward-deployed job titles</em>. Andreessen Horowitz.", "https://a16z.com/forward-deployed-job-titles/"),
 "fortune": ("Fore, P. (2026, September 3). One of the fastest-growing jobs in Silicon Valley sends engineers straight to customers' offices to get AI up and running—and pays more than $188,000. <em>Fortune</em>.", "https://fortune.com/2026/09/03/forward-deployed-engineers-fast-growing-six-figure-silicon-valley-job-integrate-ai-with-customers-tech-careers-palantir/"),
 "bloom": ("Chiu, H. (2025, November 18; updated 2026, January 25). <em>What I learned analyzing 1K forward deployed engineer jobs</em>. Bloomberry.", "https://bloomberry.com/blog/i-analyzed-1000-forward-deployed-engineer-jobs-what-i-learned/"),
 "cognite": ("Cognite. (2026). <em>Forward Deployed AI Engineer</em> [Job posting]. Retrieved December 22, 2026.", "https://job-boards.eu.greenhouse.io/cognite/jobs/5034372101"),
 "openai": ("OpenAI. (2026). <em>Forward Deployed Engineer (FDE), Financial Services, NYC</em> [Job posting]. Retrieved December 22, 2026.", "https://jobs.ashbyhq.com/openai/c90cfa58-7513-4998-a1ce-f6168dd8fc95"),
 "cohere": ("Cohere. (2026). <em>Forward Deployed Engineer, Sovereign AI</em> [Job posting]. Retrieved December 22, 2026.", "https://jobs.ashbyhq.com/cohere/556467eb-3dc8-46e2-b015-277872210997"),
 "turing": ("Turing. (2026). <em>Staff Forward Deployed Engineer</em> [Job posting]. Retrieved December 22, 2026.", "https://job-boards.greenhouse.io/turing/jobs/6299525004"),
 "neon": ("Neon. (2026). <em>Forward Deployed Engineer</em> [Job posting]. Retrieved December 22, 2026.", "https://jobs.ashbyhq.com/Neon/244b2337-7b43-4be7-9ef1-f7659ba7b0af"),
 "a16z": ("Schmidt, J. (2025, June 4). <em>Trading margin for moat: Why the forward deployed engineer is the hottest job in startups</em>. Andreessen Horowitz.", "https://a16z.com/services-led-growth/"),
 "rand": ("Ryseff, J., De Bruhl, B. F., &amp; Newberry, S. J. (2024). <em>The root causes of failure for artificial intelligence projects and how they can succeed: Avoiding the anti-patterns of AI</em> (RR-A2680-1). RAND Corporation.", "https://www.rand.org/pubs/research_reports/RRA2680-1.html"),
 "ives": ("Ives, B., &amp; Olson, M. H. (1984). User involvement and MIS success: A review of research. <em>Management Science, 30</em>(5), 586–603.", "https://doi.org/10.1287/mnsc.30.5.586"),
 "thong": ("Thong, J. Y. L., Yap, C.-S., &amp; Raman, K. S. (1996). Top management support, external expertise and information systems implementation in small businesses. <em>Information Systems Research, 7</em>(2), 248–267.", "https://doi.org/10.1287/isre.7.2.248"),
 "sh98": ("Schmidt, F. L., &amp; Hunter, J. E. (1998). The validity and utility of selection methods in personnel psychology: Practical and theoretical implications of 85 years of research findings. <em>Psychological Bulletin, 124</em>(2), 262–274.", "https://doi.org/10.1037/0033-2909.124.2.262"),
 "s22": ("Sackett, P. R., Zhang, C., Berry, C. M., &amp; Lievens, F. (2022). Revisiting meta-analytic estimates of validity in personnel selection: Addressing systematic overcorrection for restriction of range. <em>Journal of Applied Psychology, 107</em>(11), 2040–2068.", "https://doi.org/10.1037/apl0000994"),
 "s23": ("Sackett, P. R., Zhang, C., Berry, C. M., &amp; Lievens, F. (2023). Revisiting the design of selection systems in light of new findings regarding the validity of widely used predictors. <em>Industrial and Organizational Psychology, 16</em>(3), 283–300.", "https://doi.org/10.1017/iop.2023.24"),
 "lev": ("Levashina, J., Hartwell, C. J., Morgeson, F. P., &amp; Campion, M. A. (2014). The structured employment interview: Narrative and quantitative review of the research literature. <em>Personnel Psychology, 67</em>(1), 241–293.", "https://doi.org/10.1111/peps.12052"),
 "bcfact": ("Province of British Columbia. (2023). <em>Pay Transparency Act: Guidance on wage or salary information on job postings</em>.", "https://www2.gov.bc.ca/assets/gov/british-columbians-our-governments/services-policies-for-government/gender-equity/pay-transparency-act-fact-sheet.pdf"),
 "bcpta": ("Province of British Columbia. (2023). <em>Pay Transparency Act</em>, SBC 2023, c. 18.", "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/23018"),
 "ont": ("Government of Ontario. (2026). Requirements related to publicly advertised job postings. In <em>Your guide to the Employment Standards Act</em>.", "https://www.ontario.ca/document/your-guide-employment-standards-act-0/requirements-related-publicly-advertised-job"),
 "egbcfaq": ("Engineers and Geoscientists BC. (2026). <em>Unauthorized practice or title: Frequently asked questions</em>.", "https://www.egbc.ca/Complaints-Discipline/Unauthorized-Practice-or-Title/Frequently-Asked-Questions"),
 "egbcfirm": ("Engineers and Geoscientists BC. (2025, November 14). <em>Regulation of firms bulletin: Use of title in registrant firms</em>.", "https://egbc.ca/getmedia/eb2971ce-4d65-4ea5-aff4-29bbb23f4bd3/2025-01-23-ROF-and-Restricted-Titles-Final.pdf"),
 "pga": ("Office of the Superintendent of Professional Governance. (2026). <em>Professional Governance Act annual report 2025–2026</em>. Province of British Columbia.", "https://professionalgovernancebc.ca/app/uploads/sites/498/2026/06/PGA-2025-26-Annual-Report-Final-for-filing.pdf"),
 "pgact": ("Province of British Columbia. (2018). <em>Professional Governance Act</em>, SBC 2018, c. 47.", "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/18047"),
 "peo": ("Professional Engineers Ontario. (2025). <em>PEO title policy: \"Engineering intern\", \"EIT\" and related titles</em>.", "https://www.peo.on.ca/sites/default/files/2025-08/unlicensed-persons-title-policy.pdf"),
 "hrc": ("Province of British Columbia. (1996). <em>Human Rights Code</em>, RSBC 1996, c. 210.", "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96210_01"),
 "cra": ("Canada Revenue Agency. (2025, December 16). <em>Contract formed outside of Quebec</em>.", "https://www.canada.ca/en/revenue-agency/services/tax/canada-pension-plan-cpp-employment-insurance-ei-rulings/employee-self-employed/contract-outside-quebec.html"),
 "copy": ("Government of Canada. (1985). <em>Copyright Act</em>, RSC 1985, c. C-42, ss. 13–14.1.", "https://laws-lois.justice.gc.ca/eng/acts/c-42/"),
 "pipa": ("Province of British Columbia. (2003). <em>Personal Information Protection Act</em>, SBC 2003, c. 63.", "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/03063_01"),
 "eval": ("Lee, Q. F. (2026). Evaluating AI agents: Why public benchmarks mislead and how to build your own evaluation. <em>Chmltech Online Journal, 105</em>(10).", "https://www.chmltech.com/post/evaluating-ai-agents-why-benchmarks-mislead-and-how-to-build-your-own-evaluation"),
}
BODY = r'''
## Introduction

An AI system that works in a demonstration often stops working when it meets a real company's data, permissions and habits. Someone has to close that gap on site, in code, with the people who will use the result. The software company Palantir gave that person a title, forward deployed software engineer, and AI vendors have since adopted both the title and the idea [@titles, @fortune].

The role attracts two practical questions. Engineers ask how to become a forward deployed engineer (FDE). Employers ask how to recognize a qualified one. The answers in circulation are often thinly sourced: growth percentages are repeated without their base, and titles are taken at face value.

This paper answers both questions from evidence that can be checked. Section 2 defines the role and weighs the claims about demand. Section 3 reports an analysis of 319 openings read directly from employers' job boards. Section 4 turns the findings into a competency model and a roadmap for candidates. Section 5 sets out when to hire an FDE and how to select one, and Section 6 covers the Canadian rules that apply. Section 7 weighs the case for and against the model, and Section 8 states the limits. The legal material is general information, not legal advice.

## What a Forward Deployed Engineer Does

### 2.1 The role

Palantir's own account draws the clearest line. Its product developers, called Devs, build one capability for many customers. Its forward deployed engineers, called Deltas, bring many capabilities to one customer [@palantir]. The company rejects the comparison with consultants, on the grounds that Deltas deploy an existing product and do far more engineering, and it reports that people move between the two roles [@palantir].

Figure 1 shows the work as a loop. The FDE takes a business problem and the systems around it, builds and evaluates a solution on the vendor's platform, and puts it into daily use. The second half of the loop is what separates the role from custom development: lessons from the field return to the product team as reusable parts.

FIG fig1 || The FDE's working loop. The blue steps happen with the customer; the amber path carries lessons back to the product, which is what separates the role from custom development. || Flow diagram in three columns. Customer: business problem, users and process; data, systems and access rules; working system in daily use. Forward deployed engineer: discover and scope, then build, integrate and evaluate, then deploy, measure and hand over. Vendor product team: a backlog of reusable parts feeds the core product. Arrows run from the customer to the engineer, from the engineer back to the customer, and from the engineer to the product backlog. ||

### 2.2 Neighboring roles and title inflation

Table 1 compares the FDE with the jobs it is most often confused with. The title alone does not settle the matter. One analyst's reading of 1,000 FDE postings from 2025 judged 60% to be builders who write production code with customers, 30% to be sales engineers under a new name and 10% to be builders of internal tools [@bloom]. One investor calls the title itself a hiring device, because it gave prestige to integration work that had been undervalued [@titles]. The test for a reader of job ads is in the verbs: "ship", "own" and "deploy" describe an FDE, while "demo" and "support the sale" describe something else.

TABLE The FDE and its neighbors. || Author's comparison, drawing on [@palantir, @bloom]. Real jobs often blend these roles.
| Role | Main output | Production code | Usual timing |
| Forward deployed engineer | A working system inside one customer, plus lessons for the product | Yes, most of the job | After the sale, for weeks to months |
| Solutions or sales engineer | Demonstrations and proofs of concept that win the sale | Some, usually prototypes | Before the sale |
| Solutions architect | Designs and technical guidance | Little | Before and just after the sale |
| Consultant | Analysis, recommendations, sometimes a custom build | Varies | For the length of the engagement |
| Customer success engineer | Adoption and support of a system already in use | Little | Ongoing |
| Product engineer | One capability for every customer | Yes | Set by the product roadmap |

### 2.3 How strong is demand?

Demand has grown quickly from a very small base, and the published figures measure different things. Lightcast data reported by *Fortune* put postings for January to August 2026 more than 1,000% above the same months of 2025, with a median advertised salary above US$188,000 against about US$145,000 for software engineers [@fortune]. An earlier analysis of job titles found growth of 1,165% between the first ten months of 2024 and of 2025 [@bloom]. The two sources agree on direction, and neither publishes enough detail to reconcile them.

Two cautions follow. Large percentages say more about the small starting base than about the size of the market. And some of the growth is relabeling, as Section 2.2 suggests. A candidate should treat the role as a real and growing niche, not as a replacement for software engineering.

## What 56 Employers Ask For

### 3.1 Method

Many technology firms publish their openings through three applicant tracking systems, Ashby, Greenhouse and Lever, each of which offers a public data feed. On December 22, 2026, feeds were read for AI, software, defense and industrial technology firms chosen by the author, using about 250 job-board addresses. Of these, 136 had live openings, 19,738 in total, and 433 titles contained "forward deployed".

Managers, product managers, bankers, researchers, interns and other roles that are not engineering jobs were removed by title. Six openings were then removed after reading, because they carry the FDE title but ask for sales, finance or procurement experience. That left 319 openings at 56 employers. The title is still applied loosely: a few of those remaining are field support or supply chain roles.

Firms often post one job in many cities, so descriptions from the same employer that shared at least 85% of their vocabulary were merged, leaving 159 distinct descriptions. The first posting's wording stands for its group, and some groups mix levels of seniority. Keyword rules then recorded which skills and conditions each description named, whether as a requirement or a preference. Skills are reported only for the 146 descriptions (54 employers) with a recognizable candidate section, cut off where pay, benefits and company text begin. That limit matters: without it, fraud warnings and company slogans raise the count for communication from 55% to about 80%. Because Palantir supplies 25 of the 159 descriptions and Databricks 14, Figure 2 also shows an average that gives each employer equal weight.

The coding rules were validated against a full reading of 30 randomly selected descriptions, carried out with AI assistance. No false positives were found for the rules tested. Recall was lower where employers paraphrased a requirement: the rules identified 11 of 14 mentions of communication (79%) and approximately 14 of 19 mentions of customer-facing experience (74%). The shares reported for these two items should therefore be read as conservative estimates. The rule for AI evaluation, which initially identified 9 of 13 mentions, was broadened before the final analysis. The coded data and analysis script are available with this paper.

### 3.2 Skills

Figure 2 shows the result. Nearly four in five candidate sections mention customers or clients. Among specific skills, Python leads at 69%, often as one option in a list of languages. Communication is second at 55%, ahead of every technical skill except Python, and the two are almost level when each employer counts equally. TypeScript or JavaScript follows at 51%, so many FDEs are expected to work on both the back end and the interface. At least one AI skill (language models, agents, retrieval, evaluation or the Model Context Protocol) is named in 47% of candidate sections, and in 74% of full descriptions.

FIG fig2 || Skills and conditions named in the candidate section of FDE job descriptions, required or preferred, December 22, 2026. Bars give the share of descriptions; diamonds give each employer equal weight. || Horizontal bar chart. Any mention of customers or clients 79 percent, Python 69, communication 55, TypeScript or JavaScript 51, customer-facing or consulting background 46, Java, C++, Go, Rust or Scala 43, cloud platform 39, integration, APIs or data pipelines 39, large language models or generative AI 38, AI agents 30, degree 24, evaluation of AI systems 23, containers or infrastructure as code 17, retrieval 16. Employer averages are higher for customer-facing background, integration and AI skills. ||

Two details matter for both sides of the hiring table. First, only about one candidate section in four names evaluation, the practice of testing an AI system against defined cases. Yet without it nobody can show that a deployment works [@eval], and OpenAI's opening for financial services counts evaluation-driven feedback among its measures of success [@openai]. Second, a degree is mentioned in 28% of the full descriptions, and 19 of those 45 say that equivalent experience will do.

### 3.3 Experience, travel and pay

Among the 111 descriptions that state a minimum, the median is five years: 17 ask for two years or less, 61 for three to five, 23 for six to eight and 10 for more. New graduates are not shut out, but their openings in this sample come mainly from Palantir and C3 AI.

Travel is mentioned as part of the job in 61% of descriptions, from occasional visits to most of the year. Of the 66 that give a figure, the median highest figure is 40%, and 32 reach 50% or more.

Pay in US dollars was advertised in 103 descriptions from 42 employers. The median range runs from about US$175,000 to US$250,000, with a median midpoint of US$215,000. Figure 3 shows how widely employers differ. Some ads say that the figure is base salary, a few include commission and many do not say. An earlier analysis of 1,000 postings found a lower median, about US$174,000 [@bloom]. The gap may reflect this sample's lean toward well-funded AI firms, the earlier dates of those postings or differences in method.

FIG fig3 || Advertised US-dollar pay for FDE openings by employer, December 22, 2026. Bars run from the lowest to the highest figure advertised; dots mark the median midpoint; the number of distinct descriptions is in brackets. Bars combine locations and levels, and a few include variable pay. || Range chart for 42 employers sorted by median midpoint, from Neon, Outreach and Sardine at the bottom, between about 80 and 140 thousand US dollars, to Anthropic at the top. The highest single figures are OpenAI at 445 and Snowflake at 437 thousand. The dashed line marks the median midpoint of 215 thousand US dollars. ||

### 3.4 Canada

Fourteen of the 319 openings listed a Canadian location, from seven employers: Cohere, Camunda, Databricks, Baseten, Cresta, MongoDB and Sardine. Toronto is named most often, all three Ottawa listings are Cohere's, two Cohere roles name Vancouver among several cities, and six openings are open to Canada without naming a city. Nine advertised pay in Canadian dollars, from CA$115,000 at the bottom of an integrations role at Sardine to CA$385,000 at the top of three Cohere roles. Two of those three serve the public sector from Ottawa, and one of them expects 20 to 40% travel and eligibility for a Top Secret clearance [@cohere]. In this sample the Canadian market is small, and pay varies widely.

## How to Become a Forward Deployed Engineer

### 4.1 A competency model

Table 2 combines the job data with the working loop. It is written for both readers of this paper: the second column tells a candidate what to produce, and the third tells an employer what to look for.

TABLE Competencies of a qualified FDE, with evidence a candidate can show and a test an employer can use. || Author's synthesis from Section 3.
| Competency | How a candidate shows it | How an employer tests it |
| Production software | A deployed application with tests, version control and a release history | Code review of the work sample; questions on a system the candidate shipped |
| Data integration | A project joining two real systems, with sign-in and permissions | A messy data set with conflicting identifiers |
| AI systems | An agent or retrieval system with its design choices explained | A design discussion covering failure, cost and security |
| Evaluation | A test set with results before and after each change | Ask for test cases first, then a critique of a flawed evaluation |
| Security and deployment | A short threat model; infrastructure defined in code | A scenario: the customer refuses administrator access |
| Discovery | A one-page scope that records what was left out | An ambiguous business problem to break down |
| Communication | A memo a plant manager could act on; a customer reference | A role play with a skeptical executive |
| Domain knowledge | Work history or a project in the customer's industry | A conversation with someone who does the job |
| Judgment | An example of work stopped, narrowed or handed back | Structured questions about past trade-offs |

### 4.2 Four starting points

*Software engineers* have the shortest route. A review of 100 working FDEs' public profiles found that 45% had been software engineers and 22% solutions engineers or architects [@bloom]. Their usual gap is time with customers, which an internal platform team, a support rotation or a pilot project can supply.

*Data scientists and machine learning engineers* bring modeling and evaluation, and usually need to add application code, sign-in, interfaces and deployment.

*Solutions engineers and consultants* already handle customers. What they must prove is production code they wrote themselves, because many FDE titles turn out to be sales roles (Section 2.2).

*Process, manufacturing and industrial engineers* may have an advantage with vendors that serve industry. The evidence here is one US opening, but a telling one. Cognite's ad for a forward deployed AI engineer serves energy, refining, chemical and manufacturing customers. It accepts experience in engineering inside an industrial company and lists process engineering, maintenance and reliability, and familiarity with time series and piping and instrumentation diagrams (P&IDs) among its preferences [@cognite]. The same ad also requires strong Python, working React skills and hands-on experience with agents. Knowing the plant can open the door, but it does not replace the software.

### 4.3 A staged roadmap

Figure 4 gives planning estimates for part-time study alongside a job. The figures are the author's judgment, not measured data, and prior experience shifts them a good deal. Each stage should end in something another person can inspect. The roadmap builds skills and evidence, not years of service: 94 of the 111 ads that state a minimum ask for three years or more, so career changers should look for employers that count engineering experience in their industry, or for junior and contract roles first.

FIG fig4 || Indicative roadmap by starting background, in months of part-time work. Estimates are the author's judgment. || Stacked bar chart of four stages for four backgrounds. Software engineer 8 months: 3 LLM systems and evaluation, 2 enterprise readiness, 3 field practice. Data scientist or ML engineer 12 months: 4 production software, 2 LLM systems, 3 enterprise readiness, 3 field practice. Solutions engineer or consultant 11 months: 4, 3, 2 and 2. Process, manufacturing or industrial engineer 17 months: 7, 4, 3 and 3. ||

1. **Production software.** Python, SQL, TypeScript, APIs, testing, containers and one cloud platform. *Output:* an application that is deployed and that others can use.
2. **LLM systems and evaluation.** Retrieval, tool use, agents, structured outputs and cost control, with a test set built before the system. *Output:* an agent on a real data source, with published results including its failures.
3. **Enterprise readiness.** Identity, permissions, secrets, logging, privacy and infrastructure as code. *Output:* the same system hardened, with a threat model.
4. **Field practice.** Real users in an internal team, a non-profit or a small business. *Output:* two case studies and a person willing to act as a reference.

The order matters. Learning agents before learning to ship software produces demonstrations, and the openings ask for production work.

### 4.4 The portfolio

Two or three complete projects say more than ten notebooks. A strong one has real users, a stated business measure, an evaluation, a record of the data problems found and a short memo on what should go back into a product. A maintenance planner's assistant that reads work orders and equipment manuals, tested on fifty past cases, would let a plant engineer show every row of Table 2. Data must be public, synthetic or used with written permission: a portfolio that exposes a former employer's records can disqualify its owner.

### 4.5 Interviews

A few employers publish their interview process. Turing's has five conversations: a recruiter call, a one-hour coding interview, a 45-minute "client readiness" interview on an ambiguous customer problem, an executive conversation and a meeting with the client [@turing]. The process at Neon, a payments firm for game publishers, includes a take-home project the candidate walks through with its engineers, two technical sessions on coding or systems design, and an hour with the head of customer success [@neon].

A candidate should therefore practice four things: writing working code while explaining it, designing an AI system with its tests and access rules, breaking down a vague request by asking questions first, and telling a customer something unwelcome. It is also fair to ask the employer how much of the week is code, who owns the commercial relationship, how travel is capped and how field work reaches the product. Vague answers suggest a sales role under a new name.

## How to Hire a Qualified FDE

### 5.1 Decide whether you need one

The model suits a firm that sells a configurable product whose value depends on each customer's systems. It suits few firms that only buy software. Figure 5 puts the decision into four questions.

FIG fig5 || Four questions to settle before opening an FDE position. || Decision tree. First: does the work need code in the customer's own systems? If no, a solutions engineer or product training. If yes: will you do this for customer after customer? If no, the vendor's own FDE or a fixed-term contract. If yes: can a product team reuse what the field learns? If no, a consultancy or implementation partner. If yes: can you support 25 to 50 percent travel and a senior salary? If no, start with a contract. If yes, hire a forward deployed engineer. ||

Many small and mid-sized buyers will stop at the second question, and that is a good outcome. Outside help can work well in small firms. A study of 114 small businesses found top management support essential to a successful information system, and good outside expertise even more critical [@thong]. In practice, the firm brings in the vendor's FDE or a contractor for a fixed term, names an internal owner and makes the transfer of knowledge a deliverable.

### 5.2 Write the job around a deployment

A useful ad describes the first two deployments: the customer, the systems, the result expected and the date. It states the share of time spent coding, the travel limit, who owns the commercial relationship and the pay range. Three choices widen the field without lowering the standard. Ask for shipped systems instead of a degree. Ask for the years the work needs instead of a round number. And ask for either software depth or industry depth, with a plan to teach the other. Sourcing should look past the title too, to integration engineers, technical founders, solutions engineers who code and plant engineers who have shipped software.

### 5.3 Choose methods that predict performance

Research on hiring gives clear guidance, with one important revision. For two decades the standard reference put work sample tests first, with an operational validity of .54, followed by structured interviews and cognitive ability tests at .51 [@sh98]. (Validity here is the correlation between the selection result and later job performance.) In 2022 Sackett and colleagues showed that many of these figures had been corrected too generously, and re-estimated them [@s22]. Figure 6 shows the change. Structured interviews now rank first at .42 and work samples fall to .33, while unstructured interviews fall to .19. Some of the change reflects newer data as well as smaller corrections, and a later update puts cognitive ability tests lower still, at .23 [@s23].

FIG fig6 || Estimated validity of five selection methods in 1998 and 2022. All fell, and structured interviews now lead. || Dot plot comparing 1998 and 2022 estimates of mean operational validity. Structured interview .51 to .42, job knowledge test .48 to .40, work sample test .54 to .33, cognitive ability test .51 to .31, unstructured interview .38 to .19. || Data from [@sh98, @s22, @s23].

Three points keep this in proportion. The estimates vary by setting: the 80% credibility interval for structured interviews runs from .18 to .66 [@s23]. Methods work better in combination, and a sound set of predictors can reach validity close to the older estimates [@s23]. And none of these studies examined FDEs, so an employer should compare its own scores with later performance. What makes an interview structured is well documented: the same job-related questions for every candidate, rating scales with described anchors and trained interviewers [@lev].

### 5.4 A selection process

Table 3 proposes a process that fits in two weeks and about six hours of a candidate's time. The work sample takes most of the time, although structured interviews now rank higher, because the ads ask for production code and an interview cannot show it. An employer short of time should keep steps 1, 3 (on code the candidate already has) and 5.

TABLE A proposed selection process for an FDE. || Author's proposal. Offer adjustments to any candidate who needs them, and the same task as a scheduled live session for those who cannot work outside hours.
| Step | Time | What happens | What it tests |
| 1. Structured screen | 30 min | Five fixed questions on shipped systems, customers and travel | Basic fit |
| 2. Work sample | 3 h limit, paid at a flat rate | Build a small working tool from messy data and a vague request; include tests and a one-page memo | Software, data, evaluation, writing |
| 3. Review of the sample | 60 min | Walk through the code, then change one requirement | Authorship, design, judgment |
| 4. Customer role play | 45 min | An interviewer plays an executive whose pilot has failed; someone who does the job asks two questions about the work | Discovery, communication, domain knowledge |
| 5. Structured interview | 45 min | Past examples of scope, conflict, security and work handed back | Judgment, reliability |
| 6. References | 2 calls | With written consent, the same questions to a former customer and a former manager | Results over time |

A sample task for an industrial vendor could supply a month of invented downtime records with inconsistent equipment names, three maintenance procedures and one line from a plant manager: "We keep losing the same pumps, can AI help?" A strong candidate asks what a failure costs, finds the duplicate names, builds something small, tests it on held-out cases and says plainly what it cannot do. Pay every candidate the same fee, never use the result, name a contact who answers questions within a day and shorten the task if a colleague cannot finish it in three hours. Tell candidates whether they may use AI coding tools; if the job allows them, the task should too. Step 3 then shows whether they understand what they submitted.

### 5.5 Score before discussing

Each interviewer scores independently, from 1 to 5, before anyone speaks. Eq. (1) combines the scores:

TEX S = \frac{1}{5}\sum_{j=1}^{7} w_j \, s_j

where w<sub>j</sub> is the weight of criterion j in percent from Table 4 and s<sub>j</sub> is its average score, so S runs from 20 to 100. A total can hide a serious weakness, so two criteria also have a floor: an average below 3 on production engineering or on customer communication ends the process, whatever the total, and any single score of 2 or less on either must be discussed. Before the first interview, agree on the total needed for an offer (70 is a starting point, not a tested cut-off) and write a description of a score of 3 for each criterion.

TABLE A proposed FDE scorecard. || The weights are the author's proposal, not research findings. For roles in a specialized industry, raise domain knowledge to 20 and use 22, 18, 13, 13, 9, 20 and 5.
| Criterion | Weight | A score of 1 | A score of 5 | Scored in steps |
| Production engineering (floor of 3) | 25 | Prototype that runs only for its author | Tested, documented and deployable by someone else | 2, 3 |
| AI system design and evaluation | 20 | Judges quality by trying a few prompts | Defines cases first, measures and explains failures | 2, 3 |
| Discovery and problem breakdown | 15 | Starts building at once | Finds the real constraint and proposes a small first step | 2, 4 |
| Customer communication (floor of 3) | 15 | Jargon, or promises made to please | Clear, candid and calm under pressure | 2, 4 |
| Data integration and security | 10 | Assumes clean data and full access | Works with least privilege and records data faults | 2, 3, 5 |
| Domain knowledge | 10 | No knowledge of the customer's work | Speaks the users' language and spots unsafe advice | 4 |
| Ownership and judgment | 5 | Blames customers or tools | Can describe work stopped or handed back, and why | 5, 6 |

Suppose a candidate scores 4, 4, 3, 5, 3, 2 and 4 in the order of Table 4. The total is 74, both floors are met and the weak point, domain knowledge, is one that training can address. Another with 5, 5, 4, 2, 4, 3 and 4 totals 81 but fails the communication floor. The second is the better programmer but is not ready for this job.

### 5.6 Warning signs

- Every project shown is a demonstration, with no users named.
- The candidate cannot say how the system failed or how that was noticed.
- All the talk is about models and none about data, permissions or adoption.
- Results are claimed for "we", and follow-up questions do not reveal what "I" did.
- Customer data from an earlier job appears in the portfolio.

### 5.7 The first 90 days, and keeping them

Cognite publishes a sensible pattern: learn the platform and shadow live work in the first month, lead part of a customer workshop or build in the second, and own a use case from scoping to deployment in the third [@cognite]. Progress is best measured by what reaches production: time to first real use, active users, results on the evaluation set, the customer's own business measure and the number of parts reused elsewhere. Hours billed and demonstrations given measure activity.

Travel and isolation are the obvious threats to keeping an FDE. Sensible safeguards include a cap on consecutive weeks away, working in pairs, time back in the product team between deployments and a career ladder that does not lead only to sales. Movement between field and product roles is common at Palantir [@palantir], and it helps the product as much as the person.

## Canadian Rules That Shape the Hire

This section is general information as of December 2026, not legal advice. Confirm the rules with the regulator or a lawyer before acting.

### 6.1 The word "engineer"

In much of Canada the job title is itself a legal question. In British Columbia, Engineers and Geoscientists BC states that people who are not registered with it may not use titles such as "software engineer" or "data engineer", and points to "developer", "designer" or "programmer" for work that is not engineering [@egbcfaq]. The rule binds the person as well as the employer, so candidates should check before using the title on a resume or profile. Bylaws updated in January 2025 also make registered firms responsible for the titles used by their employees and contractors [@egbcfirm]. The regulator's guidance does not mention "forward deployed engineer", but the same reasoning would seem to apply.

The position may change. Amendments in May 2025 gave the provincial government clearer power to permit titles such as "software engineer" by regulation. The latest annual report on the Act, for 2025–2026, says only that government may decide to do so, and notes that Alberta lifted its restriction in 2023 [@pga]. Until a regulation is made, the cautious course for a BC employer is a title such as "forward deployed developer" or "AI deployment specialist". The Act also covers descriptions that imply a right to practice [@pgact], so ask the regulator before describing the work as "forward deployed engineering". Hiring a registered professional is the other route, but that person must still practice within their competence, and the firm may need a permit.

The issue is not limited to British Columbia. Professional Engineers Ontario states that unlicensed people may not use "engineer" in a title unless another Ontario law allows it, although most uses of "engineering" are permitted [@peo]. Quebec also reserves the title. Check the rules of the province where the person works.

### 6.2 Advertising, contracts and data

Table 5 lists the other rules most likely to apply. British Columbia's pay rule covers employers of every size [@bcfact], while Ontario's 2026 rules start at 25 employees [@ont]. Many FDE openings exceed Ontario's CA$200,000 threshold and so fall outside its pay disclosure rule, but the other Ontario duties still apply.

TABLE Canadian checks before advertising and signing. || General information as of December 2026, not legal advice. Uncited entries are general practice points to confirm with a lawyer. Other provinces differ, notably Quebec.
| Topic | What the rule says | What to do for an FDE |
| Pay in job ads, BC | State the expected pay or range; do not ask applicants for pay history [@bcpta] | Post a real range; the rule covers all BC employers, and remote roles that a BC resident could fill [@bcfact] |
| Job ads, Ontario (25 or more employees) | State pay, or a range no wider than CA$50,000, unless the pay or the top of the range exceeds CA$200,000; disclose AI used in screening; say whether the vacancy exists; do not require Canadian experience; tell interviewed applicants within 45 days of their last interview whether a decision has been made [@ont] | Add these statements to the ad template and keep records for three years |
| Employee or contractor | The facts decide: control, tools, subcontracting, financial risk, investment and chance of profit [@cra] | A "contractor" who works full time under your direction on your laptop may be an employee; ask for a ruling if unsure |
| Ending a contract | Ending a fixed term early can be costly if the termination clause is missing or invalid, and some contractors are owed notice | Have a lawyer draft the term, termination, confidentiality and non-solicitation clauses |
| Ownership of code | An employer generally owns work made in the course of employment; a contractor's work needs a written assignment, and moral rights can be waived but not assigned [@copy] | Sign the assignment and waiver before work starts; list the contractor's existing tools |
| Personal information, BC | An organization stays responsible for information under its control, even in someone else's hands, and must make reasonable security arrangements [@pipa] | Give least access, log it, use approved AI services only and remove access on the last day |

Other rules can apply to this role in particular: work permits before any cross-border assignment, federal privacy law and Quebec's privacy law when personal information leaves a province, overtime and travel time, and workers' compensation and insurance at customer sites.

Human rights law covers the whole process. British Columbia bars job ads that state a preference based on grounds such as age, place of origin, family status or disability, unless it is a genuine occupational requirement [@hrc]. Avoid phrases such as "recent graduate" or "digital native". Score what is said, not the accent it is said in. Before rejecting someone over travel, consider whether a disability or family duty can be accommodated. Ask for citizenship or a clearance only where the contract requires it.

## Does the Model Work?

The case for FDEs starts from why AI projects fail. RAND researchers interviewed 65 people, 50 in industry and 15 in academia, and found five leading causes: misunderstanding the problem, lacking the right data, chasing technology instead of the user's need, weak infrastructure and problems too hard for AI [@rand]. An FDE works directly on the first three. Investors add a commercial argument: ServiceNow and Workday went public with gross margins well below the software norm because of implementation work, and those margins later rose [@a16z].

The case for caution is just as real. The commercial argument is drawn from two survivors. Work done for one customer can become a maintenance burden unless a product team absorbs it, and heavy travel can wear people out. Most important, the searches made for this paper found no controlled study comparing deployments with and without FDEs; the evidence they turned up was vendor statements and case stories.

History suggests humility. In 1984 Ives and Olson reviewed the research on involving users in system development, an idea that practitioners were widely urged to adopt, and concluded that its benefits had not been convincingly demonstrated because the studies were weak [@ives]. FDEs are at a similar point. A firm with several deployments can improve on this cheaply. It can record time to first production use, adoption after 90 days and support load for every deployment, with and without an FDE, and compare them.

## Limitations

- **Sample.** The employers were chosen by the author, use three job-board systems and lean toward US AI firms. Many other users of the title, including Salesforce and the large consultancies, publish openings elsewhere and are not included. The percentages describe this sample, not the whole market.
- **One day.** The feeds were read once. Some openings are old listings that may be kept open for a pool of candidates.
- **Keyword rules.** Automated coding misses unusual wording and does not separate required from preferred skills. Merging at 75% or 95% shared vocabulary instead of 85% changes the number of descriptions but moves the main shares by only a few points.
- **Transfer.** Selection research covers many occupations but not FDEs. The roadmap, scorecard weights and process are proposals to be tested.
- **Law.** Rules change and depend on facts. Confirm them with the regulator or a lawyer before acting.
- **Competing interests.** Chmltech provides AI consulting and training services and could benefit from interest in this role.

## Conclusions

For an engineer, qualifying as an FDE is a matter of evidence. The openings ask for people who write production code, communicate well, understand AI systems and can work directly with customers. On this evidence, a sensible preparation is to ship two or three small systems for real users, test them honestly and write down what was learned. Engineers from plants and factories need not start over: they can add software to what they know and aim first at vendors that serve their industry.

For an employer, the first decision is whether the work calls for an FDE at all. If it does, the best-supported method is unglamorous: a job described by its deployments, a realistic work sample, the same structured questions for everyone and scores written down before discussion. In Canada, settle the title before posting the ad. Then measure the deployments, because the difference the role makes has yet to be shown.
'''
