# Sample Run 2 – AI in Cybersecurity

Date: 2 December 2026

## Actual Terminal Output


Enter your research goal: Research how artifificial intelligence is used to cybersecurity, including threat detection, fraud prevention, and security challenges.

============================================================
AUTONOMOUS RESEARCH AGENT
============================================================

USER GOAL:
Research how artifificial intelligence is used to cybersecurity, including threat detection, fraud prevention, and security challenges.

PHASE 1: GENERATING PLAN

VISIBLE PLANNING TRACE:
{
    "goal": "Research how artificial intelligence is used in cybersecurity, including threat detection, fraud prevention, and security challenges.",
    "steps": [
        {
            "step": 1,
            "tool": "web_search",
            "input": {
                "query": "artificial intelligence in cybersecurity threat detection"
            },
            "reason": "Search for how AI is applied to detect threats in cybersecurity."
        },
        {
            "step": 2,
            "tool": "web_search",
            "input": {
                "query": "AI applications in fraud prevention cybersecurity"
            },
            "reason": "Search for specific use cases and methods of AI in fraud prevention."
        },
        {
            "step": 3,
            "tool": "web_search",
            "input": {
                "query": "security challenges and risks of AI in cybersecurity"
            },
            "reason": "Identify the challenges, vulnerabilities, and risks associated with using AI in security."
        },
        {
            "step": 4,
            "tool": "read_webpage",
            "input": {
                "url": "https://www.cisa.gov/topics/cybersecurity-best-practices/artificial-intelligence"
            },
            "reason": "Read an authoritative source on AI cybersecurity best practices and challenges."
        }
    ]
}

PHASE 2: EXECUTING WEB SEARCH

=======================================================
EXECUTING STEP 1
Selected tool: web_search
Reason: Search for how AI is applied to detect threats in cybersecurity.

Attempt 1/3
Input: {'query': 'artificial intelligence in cybersecurity threat detection'}
Tool execution successful!

=======================================================
EXECUTING STEP 2
Selected tool: web_search
Reason: Search for specific use cases and methods of AI in fraud prevention.

Attempt 1/3
Input: {'query': 'AI applications in fraud prevention cybersecurity'}
Tool execution successful!

=======================================================
EXECUTING STEP 3
Selected tool: web_search
Reason: Identify the challenges, vulnerabilities, and risks associated with using AI in security.

Attempt 1/3
Input: {'query': 'security challenges and risks of AI in cybersecurity'}
Tool execution failed: No results found.
RECOVERY: Trying another approach...

Attempt 2/3
Input: {'query': 'security challenges and risks of AI in cybersecurity official sources'}
Tool execution successful!

ACTUAL SEARCH RESULTS:
[
    {
        "title": "Artificial Intelligence in Cybersecurity Threat Detection",
        "url": "https://www.researchgate.net/publication/384127618_Artificial_Intelligence_in_Cybersecurity_Threat_Detection",
        "snippet": "Sep 13, 2024 \u00b7 This paper aims to explore the application of AI in cybersecurity threat detection, firstly outlining the current status of the development of AI technology in cybersecurity, and then..."
    },
    {
        "title": "Artificial Intelligence in Cybersecurity Threat Detection ...",
        "url": "https://ijrti.org/papers/IJRTI2508013.pdf",
        "snippet": "Artificial Intelligence (AI), with its advanced capabilities in data processing and pattern recognition, has emerged as a vital component in enhancing cybersecurity defenses. This paper explores the application of AI in cybersecurity threat detection, beginning with a review of current developments in AI-based security technologies."
    },
    {
        "title": "Artificial intelligence (AI) cybersecurity solutions - IBM",
        "url": "https://www.ibm.com/solutions/ai-cybersecurity",
        "snippet": "IBM Security\u00ae provides transformative, AI-powered solutions that optimize analysts\u2019 time\u2014by accelerating AI threat detection and mitigation, expediting responses and protecting user identity and datasets. This approach also includes keeping cybersecurity teams in the loop and in charge."
    },
    {
        "title": "AI in Cyber Security: Threat Detection Trends in 2026",
        "url": "https://www.analyticsinsight.net/cybersecurity/ai-in-cyber-security-how-artificial-intelligence-is-transforming-threat-detection",
        "snippet": "Sep 24, 2026 \u00b7 Explore AI in cybersecurity, how AI is used in cybersecurity, and agentic AI in cybersecurity to strengthen threat detection, response, and protection."
    },
    {
        "title": "Artificial Intelligence in Cybersecurity Threat Detection",
        "url": "https://ijsret.com/wp-content/uploads/2025/03/IJSRET_V11_issue2_325.pdf",
        "snippet": "sures inadequate in combating sophisticated cyberattacks. Artificial Intelligence (AI) has emerged as a crucial technology in cybersecurity, offering enhanced threat detection through achine learning, deep learning, and behavioral analytics. AI-driven cybersecurity solutions can analyze vast datasets in real time, detect anomalies,"
    },
    {
        "title": "4 key steps to tackling AI-fuelled cyber fraud | World ...",
        "url": "https://www.weforum.org/stories/cybersecurity/ai-global-cyber-fraud-roadmap",
        "snippet": "Mar 31, 2026 \u00b7 How can collaboration across the digital ecosystem mitigate and prevent cyber fraud in an AI era? A new report outlines key strategies."
    },
    {
        "title": "(PDF) AI-Enabled Fraud Detection and Cyber security",
        "url": "https://www.researchgate.net/publication/389555373_AI-Enabled_Fraud_Detection_and_Cyber_security",
        "snippet": "Mar 4, 2025 \u00b7 Through a comprehensive review of existing literature and case studies, this research highlights the strengths and limitations of AI in cyber security and fraud prevention."
    },
    {
        "title": "Understanding AI Fraud Detection and Prevention in 2026",
        "url": "https://www.digitalocean.com/resources/articles/ai-fraud-detection",
        "snippet": "Dec 30, 2025 \u00b7 Discover how AI fraud detection is transforming the way businesses safeguard against financial crimes, suspicious transactions, and fraudulent activities."
    },
    {
        "title": "Artificial intelligence in fraud prevention: Exploring ...",
        "url": "https://www.researchgate.net/publication/383264952_Artificial_intelligence_in_fraud_prevention_Exploring_techniques_and_applications_challenges_and_opportunities",
        "snippet": "Jun 1, 2024 \u00b7 AI's application in fraud prevention extends beyond detection to proactive measures. Predictive analytics powered by AI can forecast potential fraud hotspots, allowing organizations..."
    },
    {
        "title": "AI solutions for fraud prevention and detection | Visa",
        "url": "https://corporate.visa.com/en/solutions/visa-protect/insights/ai-fraud-detection.html",
        "snippet": "Cybercriminals now use artificial intelligence (AI) to power faster, more targeted and more complex fraud attacks \u2014 from deploying adaptive malware and automating large-scale phishing campaigns to generating convincing deepfakes that can impersonate customers, employees or executives."
    },
    {
        "title": "Cyber security risks to artificial intelligence - GOV.UK",
        "url": "https://www.gov.uk/government/publications/research-on-the-cyber-security-of-ai/cyber-security-risks-to-artificial-intelligence",
        "snippet": "May 15, 2024 \u00b7 The findings were mapped in tables that include the cyber security vulnerabilities throughout the AI lifecycle, and their exploitation and impact."
    },
    {
        "title": "Artificial Intelligence and Cybersecurity: Balancing Risks ...",
        "url": "https://reports.weforum.org/docs/WEF_Artificial_Intelligence_and_Cybersecurity_Balancing_Risks_and_Rewards_2025.pdf",
        "snippet": "Historically, insufficient attention has been given to the potential cybersecurity risks of AI adoption and use. This report highlights the steps that need to be taken to ensure that cybersecurity is fully embedded within the AI adoption life cycle."
    },
    {
        "title": "AI-Driven Cybersecurity Threats: A Survey of Emerging Risks ...",
        "url": "https://arxiv.org/html/2601.03304",
        "snippet": "Jan 6, 2026 \u00b7 AI has introduced a new era of cybersecurity challenges by morphing the threats into layered, intelligent, and scalable attack vectors. This paper has examined four types of AI-driven threats: deepfakes, adversarial attacks, automated malware, AI phishing, and AI social engineering."
    },
    {
        "title": "Cybersecurity Framework Profile for Artificial Intelligence",
        "url": "https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8596.iprd.pdf",
        "snippet": "The Cybersecurity Framework Profile for Artificial Intelligence (AI) Profile (\u201cCyber AI Profile\u201d or \u201cThe Profile\u201d) will provide guidelines for managing cybersecurity risk related to AI systems as well as identifying opportunities for using AI to enhance cybersecurity capabilities."
    },
    {
        "title": "Artificial Intelligence Cybersecurity Challenges - ENISA",
        "url": "https://www.enisa.europa.eu/publications/artificial-intelligence-cybersecurity-challenges",
        "snippet": "Dec 15, 2020 \u00b7 This report presents the Agency's active mapping of the AI cybersecurity ecosystem and its Threat Landscape, realised with the support of the Ad-Hoc Working Group on Artificial Intelligence Cybersecurity."
    }
]

PHASE 3: GEMINI SELECTS REAL SOURCE URLS

SELECTED SOURCE URLS:
[
    "https://ijrti.org/papers/IJRTI2508013.pdf",
    "https://www.researchgate.net/publication/383264952_Artificial_intelligence_in_fraud_prevention_Exploring_techniques_and_applications_challenges_and_opportunities",
    "https://arxiv.org/html/2601.03304"
]

PHASE 4: READING SELECTED WEBPAGES

=======================================================
EXECUTING STEP 1
Selected tool: read_webpage
Reason: Read an actual webpage returned by web search to collect research evidence.

Attempt 1/3
Input: {'url': 'https://ijrti.org/papers/IJRTI2508013.pdf'}
Tool execution failed: The URL did not return an HTML webpage.
RECOVERY: Trying another approach...

Attempt 2/3
Input: {'url': 'https://ijrti.org/papers/IJRTI2508013.pdf'}
Tool execution failed: The URL did not return an HTML webpage.
RECOVERY: Trying another approach...

Attempt 3/3
Input: {'url': 'https://ijrti.org/papers/IJRTI2508013.pdf'}
Tool execution failed: The URL did not return an HTML webpage.
All recovery attempts failed.

=======================================================
EXECUTING STEP 2
Selected tool: read_webpage
Reason: Read an actual webpage returned by web search to collect research evidence.

Attempt 1/3
Input: {'url': 'https://www.researchgate.net/publication/383264952_Artificial_intelligence_in_fraud_prevention_Exploring_techniques_and_applications_challenges_and_opportunities'}
Tool execution failed: Webpage request failed: 403 Client Error: Forbidden for url: https://www.researchgate.net/publication/383264952_Artificial_intelligence_in_fraud_prevention_Exploring_techniques_and_applications_challenges_and_opportunities
RECOVERY: Trying another approach...

Attempt 2/3
Input: {'url': 'https://www.researchgate.net/publication/383264952_Artificial_intelligence_in_fraud_prevention_Exploring_techniques_and_applications_challenges_and_opportunities'}
Tool execution failed: Webpage request failed: 403 Client Error: Forbidden for url: https://www.researchgate.net/publication/383264952_Artificial_intelligence_in_fraud_prevention_Exploring_techniques_and_applications_challenges_and_opportunities
RECOVERY: Trying another approach...

Attempt 3/3
Input: {'url': 'https://www.researchgate.net/publication/383264952_Artificial_intelligence_in_fraud_prevention_Exploring_techniques_and_applications_challenges_and_opportunities'}
Tool execution failed: Webpage request failed: 403 Client Error: Forbidden for url: https://www.researchgate.net/publication/383264952_Artificial_intelligence_in_fraud_prevention_Exploring_techniques_and_applications_challenges_and_opportunities
All recovery attempts failed.

=======================================================
EXECUTING STEP 3
Selected tool: read_webpage
Reason: Read an actual webpage returned by web search to collect research evidence.

Attempt 1/3
Input: {'url': 'https://arxiv.org/html/2601.03304'}
Tool execution successful!

PHASE 5: GENERATING RESEARCH SUMMARY

PHASE 6: GENERATING REPORTS

REPORTS GENERATED SUCCESSFULLY

JSON REPORT:
C:\Users\SRISTI ROY\OneDrive\Desktop\autonomous-research-agent\outputs\report.json

MARKDOWN REPORT:
C:\Users\SRISTI ROY\OneDrive\Desktop\autonomous-research-agent\outputs\report.md

FINAL RESEARCH SUMMARY:
# Research Report: AI-Driven Cybersecurity Threats and Technologies

## 1. Key AI Developments Supported by Evidence
Based on the provided evidence, three key AI-related developments are identified in the cybersecurity landscape:
1. **Deepfakes and Synthetic Media**
2. **Adversarial AI Attacks and Data Poisoning**
3. **Automated Malware Generation and AI-Powered Social Engineering**

---

## 2. Short Explanation of Each Development

* **Deepfakes and Synthetic Media:** Utilizing technologies such as Generative Adversarial Networks (GANs), voice cloning, face swaps, and text-to-video tools, malicious actors can generate convincing synthetic audio, video, and text to impersonate individuals or fabricate media.
* **Adversarial AI Attacks:** Techniques such as the Fast Gradient Sign Method (FGSM), Projected Gradient Descent (PGD), C&W, and tools like CleverHans and the ART Toolkit are used to target machine learning models. This includes "data poisoning," where adversaries manipulate training data to compromise AI systems, leading to misclassifications or model evasion.
* **Automated Malware Generation and AI-Powered Social Engineering:** Cybercriminals use Large Language Models (LLMs), tools like FraudGPT and WormGPT, and polymorphic engines/obfuscators (e.g., BlackMamba AI malware) to automate the creation of malware and execute sophisticated social engineering scams, such as AI-driven phishing and deepfake-enabled fraud.

---

## 3. Potential vs. Proven Real-World Applications (Adversarial & Defensive Context)

* **Proven / Documented Real-World Incidents (Attacks):**
  * **Deepfakes & Synthetic Media:** Documented ten-fold global increases in deepfake incidents, including identity fraud involving ID cards (accounting for ~75% of cases), political deepfakes in Canada (where 1 in 4 Canadians encountered fake political content prior to April 2025), and AI-generated scams utilizing celebrity voices (affecting 20% of Americans overall and 33% of 18–34 year-olds).
  * **Social Engineering:** A high-profile $25M Hong Kong executive fraud case utilizing a Zoom deepfake, alongside pig butchering scams and CEO voice fraud.
  * **Automated Malware:** Incidents such as the 2022 AIIMS ransomware attack, WannaCry, and BlackMamba AI malware.
  * **Adversarial AI:** Real-world model evasion in Connected and Autonomous Vehicles (CAVs) and adversarial image classification errors.
* **Potential Defensive Applications:**
  * **Detection and Monitoring:** The use of Explainable AI (XAI) frameworks (such as n-gram analysis), wavelet-transformed feature extraction, Weighted linguistic pattern detection, Extended Detection and Response (EDR/XDR) systems, User and Entity Behavior Analytics (UEBA), and scam detection models.
  * **Mitigation Techniques:** Adversarial training, defensive distillation, gradient masking, certified robustness, biometric authentication, and human-in-the-loop review processes.

---

## 4. Important Limitations or Concerns

* **Detection Deficiencies:** Current deepfake detection models exhibit significant performance drops in uncontrolled, real-world conditions. For instance, benchmarks like "Deepfake-Eval-2024" show area under the curve (AUC) drops for video (50%), audio (48%), and image (45%) detection.
* **Vulnerability to Spoofing:** Many deep learning detectors rely on surface artifacts or background cues and operate as "black box" models, making them vulnerable to adversarial spoofing, zero-day manipulations, and context, lighting, or language changes.
* **Broader Systemic Risks:** The dual-use nature of AI introduces severe risks to privacy, public trust, and digital ecosystems, amplified by a lack of multi-modal approaches and inconsistent legal enforcement.

---

## 5. Source URLs

* https://arxiv.org/html/2601.03304

FINAL EXECUTION SUMMARY:
{
    "total_steps": 6,
    "successful_steps": 4,
    "failed_steps": 2,
    "recovered_steps": 1
}

REPORT FILES:
{
    "json": "C:\\Users\\SRISTI ROY\\OneDrive\\Desktop\\autonomous-research-agent\\outputs\\report.json",
    "markdown": "C:\\Users\\SRISTI ROY\\OneDrive\\Desktop\\autonomous-research-agent\\outputs\\report.md"
}
(venv) PS C:\Users\SRISTI ROY\OneDrive\Desktop\autonomous-research-agent> 
