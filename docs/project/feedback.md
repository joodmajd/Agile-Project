# User validation and feedback log

**Status: Draft for team verification.** This log is based on three team-supplied notes and records three reported sessions; it does not independently confirm that the participants were real users or that they consented to have their quotes recorded or shared. Dates and severity ratings were not provided. Keep participants anonymous and verify session details and quote consent with the team before formal submission. The `US` labels below are local backlog IDs, not confirmed Jira keys.

## Session log

| Participant label (anonymous) | Date | User type | Task tried | Observation / quote (team-supplied; consent unconfirmed) | Severity / frequency |
|---|---|---|---|---|---|
| U1 | Not recorded | Not specified | Complete a quiz / choose a course | “The quiz was easy to use, but I didn't know which course to pick.” | One reported note; severity not rated |
| U2 | Not recorded | TA | Add a question | “Adding a question as TA was clear.” | One reported note; severity not rated |
| U3 | Not recorded | Not specified | View score / retry quiz | “The score page was helpful, but I wanted to retry.” | One reported note; severity not rated |

## Findings and decisions

| Finding | Evidence count | Decision | Backlog item / priority | Shipped change / reason deferred |
|---|---:|---|---|---|
| Course choice was unclear to U1. | 1 of 3 reported notes | Refine course-selection context in US09; keep its existing High rank until more sessions establish frequency and severity. | US09 (local ID); High unchanged. Jira key/status not supplied. | Updated the local backlog criterion. No UI change shipped; validate the clearer labels with more learners first. |
| TA question entry was clear to U2. | 1 of 3 reported notes | Keep the authoring flow; this is a positive signal, not a reason to change it. | US01 / US02 (local IDs); no rank change. | No change needed from this note. |
| U3 wanted to retry after seeing a score. | 1 of 3 reported notes | Added an unranked backlog candidate, US17, to clarify and support another attempt. | US17 (local candidate only); unranked and unestimated. No Jira issue confirmed. | No code change shipped. The result page already offers “Try another quiz”; follow up to learn whether U3 expected the same questions or a fresh quiz. |

## Reflection for final retrospective

- **What assumption was challenged?** The course code and week fields were assumed to be enough context. U1's note shows that at least one learner could not tell which course to choose.
- **What changed in the product/backlog and why?** The local US09 acceptance criterion now requires course choices to include enough context to identify them. US17 records the retry request as a candidate. These are local backlog updates; no Jira change or code shipment is claimed.
- **What feedback did not change the product, and why?** U2 found TA question entry clear, so no change was justified by that single positive note. For U3, the results page already offers another quiz, but the request does not establish whether the learner wanted the same question set or a new one.
- **How will the team validate whether its change helped?** After the team verifies the notes and quote consent, observe at least three more learners choosing a course without prompting. Record whether they select the intended course and whether they ask for help. Ask anyone requesting a retry whether they expect the same questions or a fresh set; use those observations to rank US09 and US17 in Jira.
