
<div align="center">

<img width="100%" alt="Jareth Valdes — Computer Engineering Student" src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,100:0891B2&height=200&section=header&text=Jareth%20Valdes&fontSize=46&fontColor=FFFFFF&fontAlignY=35&desc=Computer%20Engineering%20Student&descAlignY=58"/>

**Cybersecurity · Cloud Security · DevSecOps · AI Security · Software Engineering**

![Mexico](https://img.shields.io/badge/Mexico-0D1117?style=flat-square)
![Open to internships](https://img.shields.io/badge/Open%20to%20Internships-0891B2?style=flat-square)
![Security Research](https://img.shields.io/badge/Security%20Research-166534?style=flat-square)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jareth-alonso-valdes-hern%C3%A1ndez-676030309/)

</div>

## 👨‍💻 About me

I'm a Computer Engineering student at **Universidad Autónoma Metropolitana (UAM), Mexico**, interested in building reliable, secure, and scalable software systems.

My current focus is the intersection of software engineering, cloud infrastructure, cybersecurity, and artificial intelligence, with particular interest in:

- Cloud Security and DevSecOps.
- AI agent security and secure tool integration.
- Linux security, sandboxing, and infrastructure hardening.
- Backend engineering and cloud-native architectures.
- Threat modeling, automated testing, and evidence-driven security research.

I enjoy transforming technical concepts into practical projects, conducting controlled experiments, and documenting both results and limitations.

I'm open to international internship opportunities, including Japan.

## 🚀 Featured projects

### 🛡️ [DepGuard Sentinel](https://github.com/Jareth92/depguard-sentinel-agentcore)

**AI Agent Security · AWS Bedrock AgentCore · Python**

![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Security](https://img.shields.io/badge/Agent%20Security-166534?style=flat-square)

A read-only dependency-manifest analysis prototype designed to explore AI agent security, restricted tool access, and untrusted input handling.

- **125 passing automated tests** and **40/40 documented security checks** in the November 21, 2026 evidence snapshot.
- Explicit tool allowlisting, input validation, and documented security boundaries.
- Defensive evaluation of untrusted inputs and prompt injection scenarios.
- Built for the AWS *Agents, Your Rules* hackathon.

*Prototype for security evaluation, not a production vulnerability scanner.*

### 🔐 [Moshi Security Lab](https://github.com/Jareth92/moshi-security-lab)

**Independent Security Research · Linux · AI Agent Isolation**

![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white)
![AppArmor](https://img.shields.io/badge/AppArmor-166534?style=flat-square)
![STRIDE](https://img.shields.io/badge/STRIDE-334155?style=flat-square)
![Integrity](https://img.shields.io/badge/SHA--256-22%2F22-brightgreen?style=flat-square)

An independent cybersecurity research project conducted in an isolated Ubuntu laboratory, exploring Linux security controls, AI coding agent isolation, remote access lifecycle validation, and responsible evidence handling.

- Inspected **5 network capture artifacts containing 225 recorded packets**.
- Reviewed **24 unique kernel audit events**, including **15 capability denials**.
- Completed **22/22 successful SHA-256 verification checks**.
- Developed a STRIDE threat model covering all six threat categories.
- Documented **10 security observations and coverage gaps**.
- Published sanitized evidence summaries, conceptual architecture diagrams, and a responsible research policy.

**Technologies:** Linux, AppArmor, Bubblewrap, OpenSSH, VirtualBox, tcpdump, Python, Git, Mermaid.

*Independent defensive research. No confirmed product vulnerability is claimed.*

[Explore the research, architecture, and experimental evidence](https://github.com/Jareth92/moshi-security-lab).

### 🖥️ [InfraSec Lab Portfolio](https://jareth92.github.io/infrastructure-security-labs/)

**Network Engineering · Linux Infrastructure · Defensive Security**

![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Routing](https://img.shields.io/badge/OSPF%20%26%20BGP-0891B2?style=flat-square)
![Labs](https://img.shields.io/badge/Labs-2%20Completed-brightgreen?style=flat-square)

An extensible, evidence-driven portfolio of isolated networking, infrastructure resilience, and defensive security experiments.

- **Secure Infrastructure Lab:** 7/7 completed phases covering Linux, virtual networking, SSH, Wireshark, firewall rules, least privilege, and audit logs.
- **Routing & Resilience Lab:** 35 documented activities across five Linux network namespaces, featuring static routing, OSPF, eBGP, controlled link failures, and reboot recovery.
- **12/12 artifact hash matches** verified against the recorded manifest in Linux and Windows in the routing lab.
- Published a GitHub Pages portfolio with conceptual topology diagrams, reported results, limitations, and sanitized case studies.

**Technologies:** Linux, VirtualBox, OpenSSH, Wireshark, UFW, FRRouting, OSPF, BGP, Python, SHA-256.

[Explore the interactive portfolio](https://jareth92.github.io/infrastructure-security-labs/) · [Technical documentation](https://github.com/Jareth92/infrastructure-security-labs).

*Controlled personal lab experiments; public summaries are not an independent audit of raw evidence.*

### 🎵 [Audio Rescue](https://github.com/Jareth92/audio-rescue)

**Data Recovery & Software Engineering · Python · SQLite · Chromaprint · FFmpeg**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-202%20Passing-brightgreen?style=flat-square)

An evidence-driven toolkit developed from a real USB data-recovery case to inspect and organize fragmented music collections safely.

- **3,493 MP3 files inventoried** with successful SHA-256 hashing.
- **185 verified file organization moves** with explicit planning and rollback support.
- **202 passing tests** in v1.0.1 on Windows.
- CI validated on Windows and Ubuntu.
- Emphasis on data integrity, reproducibility, and safe filesystem operations.

[Explore the source, architecture, and case study](https://github.com/Jareth92/audio-rescue).

## 🛠️ Currently building

### ☁️ SyncBridge

*Full-stack application — Work in progress*

Developing a full-stack application as part of the AWS Amplify hackathon, exploring:

- React, TypeScript, and Vite.
- PostgreSQL and database constraints.
- AWS Amplify and cloud-native architecture.
- FastAPI and local LLM integration.
- Authentication, authorization, secure design, and automated testing.

### 🤖 Local LLM Gateway

*Local AI infrastructure — Experimental project*

Exploring the integration of locally hosted language models through a Python-based API gateway.

- FastAPI and Ollama integration.
- Local model discovery and service health checks.
- GPU-accelerated inference.
- Model resource consumption and context management.
- AI coding agent integration and evaluation.

### 🎨 Figma MCP Lab

*AI-assisted design and development experimentation*

Exploring the integration of Figma, MCP, and AI coding agents to improve design-to-code workflows, frontend prototyping, and developer productivity.

## ⚡ Technology stack

| Area | Technologies and tools |
| :--- | :--- |
| Programming | Python, C++, C, Java, JavaScript, TypeScript |
| Backend & APIs | FastAPI, REST APIs |
| Databases | SQL, SQLite, PostgreSQL |
| Cloud & Infrastructure | AWS, Docker, Terraform, Linux, VirtualBox |
| Networking & Routing | TCP/IP, Linux Network Namespaces, FRRouting, OSPF, BGP, VLANs |
| Cybersecurity | AppArmor, Bubblewrap, OpenSSH, Wireshark, tcpdump, UFW |
| Security Methodologies | STRIDE, Least Privilege, Evidence Integrity, Threat Modeling |
| AI & Agent Technologies | AWS Bedrock AgentCore, Ollama, PyTorch, MCP |
| Frontend | React, TypeScript, Vite |
| DevSecOps & Development | Git, GitHub Actions, Bash, PowerShell, Automated Testing, CI/CD |

<div align="center">

<img alt="Technology stack" src="https://skillicons.dev/icons?i=python,cpp,c,java,js,ts,fastapi,react,postgres,sqlite,aws,docker,terraform,linux,bash,powershell,git,githubactions,pytorch&perline=10"/>

</div>

## 🔬 Security research interests

| Research area | Current focus |
| :--- | :--- |
| AI Security | Prompt injection, untrusted inputs, and agent security boundaries |
| Cloud Security | IAM, least privilege, and secure cloud architectures |
| Linux Security | Mandatory Access Control, namespaces, and capabilities |
| DevSecOps | Automated testing, dependency security, and secure development |
| Network Security | Network isolation, encrypted communication, and traffic analysis |
| Digital Forensics Fundamentals | Evidence preservation, hashing, and integrity verification |

## 🎓 Certification preparation

| Certification | Status |
| :--- | :--- |
| [AWS Certified Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/) | In preparation — not yet certified |

## 📚 Currently learning

- Cloud security, AWS IAM, infrastructure as code, and DevSecOps.
- AI agent security, secure tool integration, and defensive evaluation.
- Linux internals, process isolation, and operating system security.
- Security monitoring, log analysis, and incident response fundamentals.
- Backend engineering, system design, and distributed systems.
- Data structures, algorithms, and competitive programming.

## 🏆 Hackathons & challenges

| Event | Focus |
| :--- | :--- |
| AWS — Agents, Your Rules | Secure AI agent development |
| AWS — Let the Agent Review You | AWS Well-Architected Security Pillar assessment |
| ICPC Huawei Online Challenge | Algorithmic optimization and multi-agent scheduling |
| AWS — Amplify Your Ideas (ongoing) | Full-stack application development |

## 🌐 Languages

| Language | Proficiency |
| :--- | :--- |
| Spanish | Native |
| English | Intermediate — actively improving |
| Japanese | Beginner — preparing for JLPT N5 |

## 🎧 Currently Listening

<div align="center">

  <a href="https://open.spotify.com/user/3122tiy66pp6i22dilj5asjwf3vy">
    <img src="https://spotify-recently-played.jeffreyca.workers.dev/svg?user=3122tiy66pp6i22dilj5asjwf3vy&count=3&unique=1&now_playing=1&progress=1&profile=off&time=0&width=520&bg_color=0D1117&accent_color=22D3EE" alt="Spotify Recently Played" />
  </a>

</div>

## 🤝 Let's connect

I'm interested in internship opportunities, open-source collaboration, defensive security research, and practical engineering challenges.

**Areas of interest:**

Cybersecurity · Cloud Security · DevSecOps · AI Security · Software Engineering

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jareth-alonso-valdes-hern%C3%A1ndez-676030309/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/j_areth/)

**Build. Secure. Learn. Repeat.**

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,100:0891B2&height=90&section=footer"/>

</div>
