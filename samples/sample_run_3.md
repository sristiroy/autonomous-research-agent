# Sample Run 3 – AI in Education

Date: 2 December 2026

## Actual Terminal Output

Enter your research goal: Research the application of artificial intelligence in education, including automated, and challenges of using AI inclassrooms.

============================================================
AUTONOMOUS RESEARCH AGENT
============================================================

USER GOAL:
Research the application of artificial intelligence in education, including automated, and challenges of using AI inclassrooms.

PHASE 1: GENERATING PLAN

VISIBLE PLANNING TRACE:
{
    "goal": "Research the application of artificial intelligence in education, including automated systems and challenges of using AI in classrooms.",
    "steps": [
        {
            "step": 1,
            "tool": "web_search",
            "input": {
                "query": "artificial intelligence in education applications automated systems"
            },
            "reason": "Find general information and common applications of AI in educational settings."
        },
        {
            "step": 2,
            "tool": "web_search",
            "input": {
                "query": "challenges of using AI in classrooms ethical privacy issues"
            },
            "reason": "Identify the primary challenges, risks, and limitations associated with deploying AI technologies in classrooms."
        }
    ]
}

PHASE 2: EXECUTING WEB SEARCH

=======================================================
EXECUTING STEP 1
Selected tool: web_search
Reason: Find general information and common applications of AI in educational settings.

Attempt 1/3
Input: {'query': 'artificial intelligence in education applications automated systems'}
Tool execution successful!

=======================================================
EXECUTING STEP 2
Selected tool: web_search
Reason: Identify the primary challenges, risks, and limitations associated with deploying AI technologies in classrooms.

Attempt 1/3
Input: {'query': 'challenges of using AI in classrooms ethical privacy issues'}
Tool execution successful!

ACTUAL SEARCH RESULTS:
[
    {
        "title": "Artificial intelligence in education: A systematic literature ...",
        "url": "https://www.sciencedirect.com/science/article/pii/S0957417424010339",
        "snippet": "Oct 15, 2024 \u00b7 Numerous applications of AI in education (AIED) have emerged. For example, Khan Academy offers Khanmigo, an AI tutor harnessing GPT-4 capabilities, delivering personalized learning support and intelligent feedback across various subjects, including mathematics, programming, and language learning."
    },
    {
        "title": "Frontiers | Artificial intelligence in education: a ...",
        "url": "https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1782626/full",
        "snippet": "Mar 13, 2026 \u00b7 Contemporary developments in AI-enabled assessment systems and dialogic tutoring platforms exemplify how advanced technologies such as sequence mining, natural language processing, and automated feedback generation are enabling truly personalized educational experiences that adapt to individual learning patterns and preferences in real-time (Che..."
    },
    {
        "title": "Artificial Intelligence in Education: Applications ...",
        "url": "https://ijeaa.cultechpub.com/index.php/ijeaa/article/view/31",
        "snippet": "Aug 8, 2025 \u00b7 Artificial Intelligence (AI) has emerged as a transformative force in education, reshaping how learning is delivered, assessed, and managed. This review critically examines the evolution, current applications, challenges, and future opportunities of AI in educational systems."
    },
    {
        "title": "Artificial Intelligence (AI) in Education",
        "url": "https://www.intel.com/content/www/us/en/learn/ai-in-education.html",
        "snippet": "AI in education can automate routine tasks, provide data-driven insights, and deliver valuable tools to improve learning. AI supports student skills development for future work, from problem-solving and social-emotional competencies to technology proficiency."
    },
    {
        "title": "Artificial Intelligence in Education: Applications, Benefits ...",
        "url": "https://ijcope.org/wp-content/uploads/2026/04/Artificial-Intelligence-in-Education-Applications-Benefits-Challenges-and-Future-Directions.pdf",
        "snippet": "Artificial Intelligence (AI) is fundamentally transforming the education sector by enabling personalized learning experiences, automating administrative tasks, and enhancing pedagogical methodologies."
    },
    {
        "title": "Ethical Challenges of Artificial Intelligence in Education",
        "url": "https://www.researchgate.net/publication/397162087_Ethical_Challenges_of_Artificial_Intelligence_in_Education",
        "snippet": "Nov 1, 2025 \u00b7 The article aims to help practitioners reap the benefits and navigate ethical challenges of integrating AI in K-12 classrooms, while also introducing instructional resources that teachers..."
    },
    {
        "title": "Challenges and Limitations of Using AI in Education",
        "url": "https://www.analyticsinsight.net/artificial-intelligence/challenges-and-limitations-of-using-ai-in-education",
        "snippet": "Jan 1, 2026 \u00b7 The main challenges of AI in education include data privacy risks, algorithm bias, cheating concerns, unequal access, and over-reliance, which weakens critical thinking."
    },
    {
        "title": "(PDF) Ethical Considerations and Challenges in the ...",
        "url": "https://www.researchgate.net/publication/384337117_Ethical_Considerations_and_Challenges_in_the_Integration_of_Artificial_Intelligence_in_Education_A_Systematic_Review",
        "snippet": "Sep 15, 2024 \u00b7 This systematic review examines those challenges in light of data privacy, algorithmic bias, ethical implications, technological hurdles, and acceptance of AI by educators and students."
    },
    {
        "title": "Ethical and regulatory challenges of Generative AI in ...",
        "url": "https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2025.1565938/full",
        "snippet": "Jun 30, 2025 \u00b7 However, it raises critical ethical concerns, including data privacy, algorithmic bias, and educational inequality, requiring comprehensive regulatory frameworks and pedagogical strategies. A Systematic Literature Review (SLR) was conducted, analyzing 53 peer-reviewed articles published between 2020 and 2024."
    },
    {
        "title": "Artificial intelligence in education: Addressing ethical ...",
        "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8455229/",
        "snippet": "Considering the different forms of bias and ethical challenges of AI applications in K-12 settings, we will focus on problems of privacy, surveillance, autonomy, bias, and discrimination (see Fig. 1)."
    }
]

PHASE 3: GEMINI SELECTS REAL SOURCE URLS

SELECTED SOURCE URLS:
[
    "https://www.sciencedirect.com/science/article/pii/S0957417424010339",
    "https://www.intel.com/content/www/us/en/learn/ai-in-education.html",
    "https://www.analyticsinsight.net/artificial-intelligence/challenges-and-limitations-of-using-ai-in-education"
]

PHASE 4: READING SELECTED WEBPAGES

=======================================================
EXECUTING STEP 1
Selected tool: read_webpage
Reason: Read an actual webpage returned by web search to collect research evidence.

Attempt 1/3
Input: {'url': 'https://www.sciencedirect.com/science/article/pii/S0957417424010339'}
Tool execution failed: Webpage request failed: 403 Client Error: Forbidden for url: https://www.sciencedirect.com/science/article/pii/S0957417424010339
RECOVERY: Trying another approach...

Attempt 2/3
Input: {'url': 'https://www.sciencedirect.com/science/article/pii/S0957417424010339'}
Tool execution failed: Webpage request failed: 403 Client Error: Forbidden for url: https://www.sciencedirect.com/science/article/pii/S0957417424010339
RECOVERY: Trying another approach...

Attempt 3/3
Input: {'url': 'https://www.sciencedirect.com/science/article/pii/S0957417424010339'}
Tool execution failed: Webpage request failed: 403 Client Error: Forbidden for url: https://www.sciencedirect.com/science/article/pii/S0957417424010339
All recovery attempts failed.

=======================================================
EXECUTING STEP 2
Selected tool: read_webpage
Reason: Read an actual webpage returned by web search to collect research evidence.

Attempt 1/3
Input: {'url': 'https://www.intel.com/content/www/us/en/learn/ai-in-education.html'}
Tool execution failed: Webpage request failed: 403 Client Error: Forbidden for url: https://www.intel.com/content/www/us/en/learn/ai-in-education.html
RECOVERY: Trying another approach...

Attempt 2/3
Input: {'url': 'https://www.intel.com/content/www/us/en/learn/ai-in-education.html'}
Tool execution failed: Webpage request failed: 403 Client Error: Forbidden for url: https://www.intel.com/content/www/us/en/learn/ai-in-education.html
RECOVERY: Trying another approach...

Attempt 3/3
Input: {'url': 'https://www.intel.com/content/www/us/en/learn/ai-in-education.html'}
Tool execution failed: Webpage request failed: 403 Client Error: Forbidden for url: https://www.intel.com/content/www/us/en/learn/ai-in-education.html
All recovery attempts failed.

=======================================================
EXECUTING STEP 3
Selected tool: read_webpage
Reason: Read an actual webpage returned by web search to collect research evidence.

Attempt 1/3
Input: {'url': 'https://www.analyticsinsight.net/artificial-intelligence/challenges-and-limitations-of-using-ai-in-education'}
Tool execution successful!

PHASE 5: GENERATING RESEARCH SUMMARY

PHASE 6: GENERATING REPORTS

REPORTS GENERATED SUCCESSFULLY

JSON REPORT:
C:\Users\SRISTI ROY\OneDrive\Desktop\autonomous-research-agent\outputs\report.json

MARKDOWN REPORT:
C:\Users\SRISTI ROY\OneDrive\Desktop\autonomous-research-agent\outputs\report.md

FINAL RESEARCH SUMMARY:
Based on the provided evidence, here is a structured research report on the application of artificial intelligence in education, its automated features, and classroom challenges.

---

# Research Report: Artificial Intelligence in Education

## 1. Key AI Developments Supported by the Evidence
Based on the provided text, the evidence directly supports three primary developments regarding AI integration in education:
1. **Personalized Learning Experiences**
2. **Automated Grading**
3. **Streamlined Administration**

---

## 2. Short Explanation of Each Development
* **Personalized Learning Experiences:** AI systems adapt to individual student needs, making educational environments more adaptable, engaging, and tailored to specific learning patterns.
* **Automated Grading:** AI technology is utilized to automatically evaluate student work, which transforms the traditional assessment and grading process.
* **Streamlined Administration:** AI tools assist educational institutions by optimizing and simplifying operational and administrative tasks.

---

## 3. Potential Real-World Applications
*(Note: Based on the provided text, AI works best as a classroom assistant rather than a replacement for teachers, making these potential applications aimed at enhancing rather than completely substituting human instruction.)*
* **Classroom Assistant Support:** Helping teachers filter through outputs, manage workloads, and support daily classroom operations.
* **Tailored Student Instruction:** Delivering customized educational content and learning pathways suited to individual student requirements.
* **Efficient Assessment:** Managing administrative workloads and processing student assessments through automated systems.

---

## 4. Important Limitations or Concerns
The use of AI in classrooms introduces several critical challenges, ethical limits, and risks:
* **Data Privacy and Security:** AI systems process large volumes of sensitive student data (academic results, behavioral patterns, and occasionally biometric data), raising risks of hacking, misuse, and identity theft.
* **Bias and Fairness in Algorithms:** If training datasets contain historical or social biases, AI systems can unintentionally perpetuate them, leading to unfair evaluations and impacting marginalized students.
* **Reduced Critical Thinking and Over-Reliance:** Convenience can foster dependency, causing students to rely on AI for immediate answers rather than solving problems independently.
* **Academic Integrity Issues:** Generative AI facilitates copying and minimal-effort production of essays, reports, and coding tasks, challenging traditional assessments.
* **Reduction of Human and Social Interaction:** Overuse risks dehumanizing education by diminishing peer collaboration, peer learning, and essential social-emotional guidance and support from human teachers.
* **Digital Divide and Inequitable Access:** Reliance on internet connectivity, tech gadgets, and tech assistance can disadvantage rural or underfunded schools that cannot afford the technology.
* **Accuracy and Misinformation:** AI can generate incorrect information or "hallucinations" with high confidence, requiring teachers to constantly verify outputs to avoid misleading students.
* **Transparency and Ethical/Commercial Concerns:** Unclear decision-making algorithms make it difficult to detect biased outcomes. Additionally, the profit motives of private companies developing these tools raise questions about student well-being and data usage.
* **Job Displacement Fears:** Concerns among teachers about losing their roles to AI can create tension in schools.

---

## 5. Source URLs
* [AI in Education: Challenges, Cybersecurity Risks, and Ethical Limits](https://www.analyticsinsight.net/artificial-intelligence/challenges-and-limitations-of-using-ai-in-education)

FINAL EXECUTION SUMMARY:
{
    "total_steps": 5,
    "successful_steps": 3,
    "failed_steps": 2,
    "recovered_steps": 0
}

REPORT FILES:
{
    "json": "C:\\Users\\SRISTI ROY\\OneDrive\\Desktop\\autonomous-research-agent\\outputs\\report.json",
    "markdown": "C:\\Users\\SRISTI ROY\\OneDrive\\Desktop\\autonomous-research-agent\\outputs\\report.md"
}
