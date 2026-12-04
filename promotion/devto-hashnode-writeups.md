# External Publication Drafts — Dev.to / Hashnode

These are publication-ready outlines based on the portfolio case studies. When publishing, use the platform's canonical URL setting and point it to the matching portfolio case study URL below. Do not paste a canonical tag into the article body.

## Draft 1: Investigating Windows Security Events 4624, 4625, and 1102

**Suggested title:** From Failed Logins to Cleared Logs: A Windows Security Event Investigation

**Suggested tags:** cybersecurity, windows, soc, blue-team

**Canonical URL:**  
https://leonapacanis725-web.github.io/leonard-portfolio/investigations/windows-security-event-investigation.html

### Article

A useful Windows security investigation does more than spot one suspicious event. It correlates authentication, privilege, account-management, and audit-log activity into a timeline.

In this simulated investigation, I reviewed Event IDs 4624, 4625, 4672, 4720, and 1102. The documented sequence included repeated failed administrator logins, a later successful login, privileged activity, creation of a new account named `backup_admin`, and a Security log clear event.

I used command-line filtering and grouping with `grep`, `sort`, and `uniq` to organize the event records. The key lesson was to correlate related events rather than treating each event as an isolated alert.

The investigation also kept evidence boundaries clear: the dataset was simulated, and the event sequence alone does not establish who was responsible or prove activity on a real organization's systems.

**What this exercise demonstrates**
- Reviewing Windows authentication and account-management events
- Building a timeline from related security events
- Identifying activity that warrants additional investigation
- Separating observed evidence from assumptions

Read the full case study and supporting project evidence:  
https://leonapacanis725-web.github.io/leonard-portfolio/investigations/windows-security-event-investigation.html

## Draft 2: How I Investigated a Simulated Phishing Email

**Suggested title:** Spotting the Signals: A Practical Phishing Email Investigation

**Suggested tags:** cybersecurity, phishing, soc, awareness

**Canonical URL:**  
https://leonapacanis725-web.github.io/leonard-portfolio/investigations/phishing-email-analysis.html

### Article

A convincing display name is not proof that an email is legitimate. A phishing investigation should examine the sender, message language, link destination, and attachments together.

In this simulated Microsoft impersonation email, I documented several warning signs: a lookalike sender domain, urgency tactics, an artificial deadline, a misleading link hostname, and an unexpected ZIP attachment.

The investigation focused on observable indicators and safe handling. I documented a phishing verdict, noted the evidence limitations, and outlined safe response steps without opening the attachment or treating the visible link text as proof of its destination.

**What this exercise demonstrates**
- Reviewing sender identity and domain clues
- Recognizing urgency and impersonation tactics
- Assessing link and attachment context safely
- Documenting a conclusion without overstating the evidence

Read the full case study and supporting project evidence:  
https://leonapacanis725-web.github.io/leonard-portfolio/investigations/phishing-email-analysis.html

---

## Publishing checklist

1. Publish the two drafts on Dev.to or Hashnode.
2. Set each post's canonical URL to the matching portfolio case study URL above.
3. Link to the full case study and its GitHub repository.
4. Keep the post's scope accurate: identify simulated exercises and avoid implying production incident response.
5. Share the published article links from the GitHub profile and relevant professional communities.
