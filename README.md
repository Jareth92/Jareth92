<div align="center">

<img width="100%" alt="Jareth Valdes — Computer Engineering Student" src="https://capsule-render.vercel.app/api?type=rect&amp;color=0:0D1117,72:382536,100:B76E91&amp;height=150&amp;section=header&amp;text=Jareth%20Valdes&amp;fontSize=46&amp;fontColor=F5B8D0&amp;fontAlignY=42&amp;desc=Computer%20Engineering%20Student&amp;descSize=18&amp;descAlignY=70&amp;descColor=E6EDF3" />

**Open to internships** · Mexico City · [LinkedIn](https://www.linkedin.com/in/jareth-alonso-valdes-hern%C3%A1ndez-676030309/) · [Lab portfolio](https://jareth92.github.io/infrastructure-security-labs/)

</div>

I'm Jareth, a Computer Engineering student at **Universidad Autónoma Metropolitana (UAM), Azcapotzalco**. I'm interested in backend engineering, cloud infrastructure, and cybersecurity.

I like testing what happens when a request arrives twice, a network link fails, or an AI agent reads untrusted data.

## Featured engineering projects

### [Audio Rescue](https://github.com/Jareth92/audio-rescue) · Python, SQLite, FFmpeg

I built Audio Rescue to organize files recovered from a USB drive. I inventoried **3,493 MP3s** and verified **185 file moves** with SHA-256. A SQLite journal lets me reverse those moves. The [v1.0.1 release notes](https://github.com/Jareth92/audio-rescue/releases/tag/v1.0.1) report **202 passing tests** on Windows.

### [DepGuard Sentinel](https://github.com/Jareth92/depguard-sentinel-agentcore) · Python, Amazon Bedrock AgentCore

I limited an AI agent to one read-only tool so it could inspect `package.json` without running package scripts. In the November 21 evaluation, the prototype passed **125 local Python tests** and **40/40 security checks** across local and AgentCore scenarios.

### [ChimpunkyPop](https://github.com/Jareth92/chimpunkypop) · Rust, Win32

I'm building a desktop pet that walks, sleeps, and wakes up in a transparent overlay. I use native Windows APIs to animate the character and handle mouse input without a browser engine.

## Open-source work and pull requests

Selected changes to my own projects as of December 31, 2026.

| Pull request | Status | What changed |
| --- | --- | --- |
| [Audio Rescue #1](https://github.com/Jareth92/audio-rescue/pull/1) | Merged | Fixed inconsistent Windows short paths in file manifests and added two regression tests. |
| [ChimpunkyPop #1](https://github.com/Jareth92/chimpunkypop/pull/1) | Open | Adds persistent pet profiles, progression, and a native menu. The PR reports **50 passing unit tests**. |
| [DepGuard #3](https://github.com/Jareth92/depguard-sentinel-agentcore/pull/3) | Draft | Documents an AWS security review and a separate November 29 run with **157 passing unit tests**. |

[![Public pull requests by Jareth92](https://img.shields.io/github/issues-search?query=is%3Apr%20is%3Apublic%20author%3AJareth92&label=Public%20PRs&style=flat-square&labelColor=0D1117&color=F5B8D0)](https://github.com/search?q=is%3Apr%20is%3Apublic%20author%3AJareth92&type=pullrequests)

## Currently building

- **SyncBridge** · An offline-first reservation app with React, TypeScript, and IndexedDB. In local PostgreSQL tests, retrying the same request returned the original result without consuming quota twice.
- **Local LLM Gateway** · A FastAPI experiment that discovers local Ollama models and checks service health.
- **Figma MCP** · I'm exploring how coding agents use design context from Figma to build frontend prototypes.

## Technology stack

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=python,cpp,c,rust,java,js,ts,react,fastapi,pytorch,postgres,sqlite,aws,docker,terraform,linux,bash,powershell,git,githubactions&amp;perline=10&amp;theme=dark" />
    <img src="https://skillicons.dev/icons?i=python,cpp,c,rust,java,js,ts,react,fastapi,pytorch,postgres,sqlite,aws,docker,terraform,linux,bash,powershell,git,githubactions&amp;perline=10&amp;theme=light" alt="Python, C++, C, Rust, Java, JavaScript, TypeScript, React, FastAPI, PyTorch, PostgreSQL, SQLite, AWS, Docker, Terraform, Linux, Bash, PowerShell, Git and GitHub Actions" />
  </picture>
</p>

| Area | Tools I use |
| --- | --- |
| Software and data | Python, TypeScript, Rust, C++, React, FastAPI, PostgreSQL, SQLite |
| Cloud and automation | AWS, Docker, Terraform, GitHub Actions, Bash, PowerShell |
| Networks and security | Linux namespaces, FRRouting, Wireshark, tcpdump, AppArmor, OpenSSH |
| AI systems | Amazon Bedrock AgentCore, Ollama, PyTorch, MCP |

## Security and infrastructure research

- **[Infrastructure & Security Labs](https://github.com/Jareth92/infrastructure-security-labs)** · I tested OSPF failover and eBGP route withdrawal across five Linux namespaces. In the [link failure experiment](https://github.com/Jareth92/infrastructure-security-labs/blob/main/labs/002-routing-and-resilience/README.md), OSPF switched to a backup route and returned to the original path when the link recovered.
- **[Moshi Security Lab](https://github.com/Jareth92/moshi-security-lab)** · I studied AI coding agent isolation in an Ubuntu VM. Of 24 kernel audit events I reviewed, 15 recorded capability denials. I published a [STRIDE threat model](https://github.com/Jareth92/moshi-security-lab/blob/main/docs/threat-model.md) and documented the limits of the experiment.

## Hackathons and technical challenges

- **AWS** · I built DepGuard for *Agents, Your Rules* and assessed it against the AWS Well-Architected Security Pillar for *Let the Agent Review You*. I'm developing SyncBridge for *Amplify Your Ideas*.
- **ICPC Huawei Online Challenge** · I worked on algorithms for multi-agent scheduling.

## Competitive programming

<div align="center">

[![LeetCode](https://img.shields.io/badge/LeetCode-jareth92-F5B8D0?style=flat-square&logo=leetcode&logoColor=FFA116&labelColor=0D1117)](https://leetcode.com/u/jareth92/)
[![Codeforces](https://img.shields.io/badge/Codeforces-Jaretho-F5B8D0?style=flat-square&logo=codeforces&labelColor=0D1117)](https://codeforces.com/profile/Jaretho)
[![HackerRank](https://img.shields.io/badge/HackerRank-Profile-F5B8D0?style=flat-square&logo=hackerrank&logoColor=00EA64&labelColor=0D1117)](https://www.hackerrank.com/profile/jarethalonsoval1)

<a href="https://leetcode.com/u/jareth92/">
  <img width="480" src="https://leetcard.jacoblin.cool/jareth92?theme=dark&font=Fira%20Code" alt="LeetCode statistics" />
</a>

</div>

## GitHub activity

<div align="center">

<img width="100%" src="./assets/github-stats.svg" alt="Jareth92 Developer Analytics" />

</div>

<div align="center">


<img width="75%" src="https://streak-stats.demolab.com?user=Jareth92&hide_border=true&background=0D1117&ring=F5B8D0&fire=B76E91&currStreakLabel=F5B8D0&sideLabels=E6EDF3&dates=9CA3AF&currStreakNum=E6EDF3&sideNums=E6EDF3" alt="GitHub streak" />

<img width="98%" src="https://github-readme-activity-graph.vercel.app/graph?username=Jareth92&bg_color=0D1117&color=F5B8D0&line=B76E91&point=FFFFFF&area=true&hide_border=true" alt="GitHub contribution activity" />

</div>

## Developer environment

I use PowerShell on Windows and Bash on Ubuntu, run isolated labs in VirtualBox, and keep experiment notes in Obsidian.

## 2027 technical roadmap

- Prepare for **HACKMEX 2027** with log analysis and incident response exercises.
- Study distributed systems by testing conflicting offline updates in SyncBridge.
- Automate network lab setup and check OSPF and BGP recovery after link failures.
- Submit a bug fix with a regression test to an external open-source project.
- Prepare for the AWS Cloud Practitioner exam and apply for international engineering internships.

## Education and languages

- **Computer Engineering** · UAM Azcapotzalco · Expected graduation in 2028
- **Languages** · Native Spanish, intermediate English, beginner Japanese
- **Exam preparation** · [AWS Certified Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/) and JLPT N5

## Coding soundtrack

<div align="center">

<a href="https://open.spotify.com/user/3122tiy66pp6i22dilj5asjwf3vy">
  <img src="https://spotify-recently-played.jeffreyca.workers.dev/svg?user=3122tiy66pp6i22dilj5asjwf3vy&amp;count=5&amp;unique=1&amp;now_playing=1&amp;progress=1&amp;profile=off&amp;time=0&amp;width=520&amp;bg_color=0D1117&amp;accent_color=F5B8D0" alt="My five most recently played tracks on Spotify" />
</a>

</div>

<div align="center">

[![Spotify](https://img.shields.io/badge/Spotify-Listening-F5B8D0?style=flat-square&logo=spotify&logoColor=1DB954&labelColor=0D1117)](https://open.spotify.com/user/3122tiy66pp6i22dilj5asjwf3vy)
[![Last.fm](https://img.shields.io/badge/Last.fm-LowySlow-F5B8D0?style=flat-square&logo=lastdotfm&logoColor=D51007&labelColor=0D1117)](https://www.last.fm/es/user/LowySlow)

</div>

## Contact

I'm open to internships in Mexico and abroad, including Japan.

<div align="center">

[LinkedIn](https://www.linkedin.com/in/jareth-alonso-valdes-hern%C3%A1ndez-676030309/) · [GitHub](https://github.com/Jareth92) · [Instagram](https://www.instagram.com/j_areth/)

<sub>Build · Secure · Learn · Repeat</sub>

</div>
