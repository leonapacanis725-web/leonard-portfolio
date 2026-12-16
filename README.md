# Leonard Portfolio

A personal portfolio showcasing hands-on cybersecurity work, technical investigations, and independent technology projects.

**Live portfolio:** [Open the website](https://leonapacanis725-web.github.io/leonard-portfolio/)

## About

This portfolio documents a practical, project-based approach to learning and building in technology. The work focuses on investigating systems, analyzing evidence, documenting findings, and developing useful independent projects.

## Cybersecurity Projects

| Project | Focus |
| --- | --- |
| [Linux Security Basics](https://github.com/leonapacanis725-web/linux-security-basics) | Linux permissions, account privileges, processes, and listening services |
| [Windows Security Investigation](https://github.com/leonapacanis725-web/windows-security-investigation) | Windows security events and investigation of suspicious account activity |
| [Network Traffic Analysis](https://github.com/leonapacanis725-web/network-traffic-analysis) | Network interfaces, routes, sockets, packet capture, and ICMP traffic |
| [Web Security Analysis](https://github.com/leonapacanis725-web/web-security-analysis) | HTTP responses, security headers, HTTPS, and TLS certificate checks |
| [SOC Alert Investigation](https://github.com/leonapacanis725-web/soc-alert-investigation) | Triage and correlation of simulated security events |

## Independent Projects

- **[Better Hacker](https://betterhacker.org/)** — A beginner cybersecurity learning platform with lessons, hands-on labs, investigations, and portfolio exercises. Recent engineering work includes Node.js automated testing, Python source-integrity validation, JavaScript syntax checks, and public job-feed validation. [Source code](https://github.com/leonapacanis725-web/Better-Hacker) · [Source-integrity PR #80](https://github.com/leonapacanis725-web/Better-Hacker/pull/80) · [Successful job-feed workflow](https://github.com/leonapacanis725-web/Better-Hacker/actions/runs/49692858798).
- **LIIFES** — An independent systems-thinking and decision-support concept focused on requirements, capabilities, risks, outcomes, and human authorization.
- **[Cybersecurity Bootcamp](https://github.com/leonapacanis725-web/cybersecurity-bootcamp)** — A 14-day hands-on learning journey covering cybersecurity investigations, scripting, technical analysis, and portfolio development.

## Built With

- HTML
- CSS
- JavaScript

## Repository Structure

```text
leonard-portfolio/
├── index.html
├── style.css
├── script.js
└── README.md
```

---

This portfolio is a work in progress. Projects are documented to reflect the work completed and evidence available in their respective repositories.


## Investigation Write-ups

Seven focused static HTML reports are published from the `investigations/` directory:

- [linux security basics](https://leonapacanis725-web.github.io/leonard-portfolio/investigations/linux-security-basics.html)
- [windows event log investigation](https://leonapacanis725-web.github.io/leonard-portfolio/investigations/windows-event-log-investigation.html)
- [network traffic analysis](https://leonapacanis725-web.github.io/leonard-portfolio/investigations/network-traffic-analysis.html)
- [web security analysis](https://leonapacanis725-web.github.io/leonard-portfolio/investigations/web-security-analysis.html)
- [linux log hunting](https://leonapacanis725-web.github.io/leonard-portfolio/investigations/linux-log-hunting.html)
- [phishing email investigation](https://leonapacanis725-web.github.io/leonard-portfolio/investigations/phishing-email-investigation.html)
- [log4shell vulnerability triage](https://leonapacanis725-web.github.io/leonard-portfolio/investigations/log4shell-vulnerability-triage.html)

Each report explains its objective, environment, methodology, findings, defensive takeaway, and limitations, and links to the supporting project. The reports are educational documentation, not claims of production-system access or penetration testing.

## Portfolio Review Service

The **Beginner Cybersecurity Portfolio & README Review** is a scoped $19 documentation review of one beginner GitHub repository. It provides written recommendations on README clarity, evidence, and organization. It is not penetration testing, live scanning, or security certification. [View the offer and illustrative sample audit](https://leonapacanis725-web.github.io/leonard-portfolio/#sample-audit).

## Automated Distribution

The repository includes a weekly evergreen-post workflow in `.github/workflows/weekly-distribution.yml`, a reusable post queue in `social/posts.json`, and a Python publisher in `scripts/weekly_social_post.py`. To activate scheduled Mastodon publishing, add a repository Actions secret named `MASTODON_ACCESS_TOKEN` for the intended account. See `social/README.md` for setup and controls.
