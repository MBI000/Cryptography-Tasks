# 1st Task — Computer & Network Security Concepts (Lecture 1 MCQs)

> **CSS301 — Cryptography** · Tutorial Sheet — Lecture 1: Computer and Network Security Concepts · 79 multiple-choice questions
> Source sheet: `CSS301_Lecture1_Tutorial_MCQs_No_Answers.pdf`


Each question is shown as a snapshot taken from the sheet, followed by the correct option and the reasoning behind it.

## Answer key

- **Q1-10:** `B` `C` `A` `B` `A` `C` `A` `B` `C` `C`
- **Q11-20:** `B` `B` `D` `B` `A` `B` `C` `C` `B` `A`
- **Q21-30:** `C` `B` `A` `B` `C` `B` `A` `C` `B` `D`
- **Q31-40:** `B` `A` `A` `B` `A` `C` `B` `B` `B` `B`
- **Q41-50:** `B` `A` `A` `B` `B` `A` `A` `A` `A` `A`
- **Q51-60:** `B` `B` `A` `B` `B` `A` `B` `B` `B` `A`
- **Q61-70:** `B` `A` `B` `B` `C` `A` `C` `B` `B` `B`
- **Q71-79:** `B` `B` `B` `B` `B` `A` `A` `A` `A`

## Part 1.1 Computer Security Concepts & CIA Triad

### Q1
![Q1 snapshot](assets/task1/q01.png)

**Answer: B** — Computer security preserves the CIA triad: Confidentiality, Integrity, Availability.

### Q2
![Q2 snapshot](assets/task1/q02.png)

**Answer: C** — Confidentiality = private information is not disclosed to unauthorized individuals.

### Q3
![Q3 snapshot](assets/task1/q03.png)

**Answer: A** — Privacy = individuals control what information about them may be collected and stored.

### Q4
![Q4 snapshot](assets/task1/q04.png)

**Answer: B** — Data integrity = information/programs change only in a specified, authorized manner.

### Q5
![Q5 snapshot](assets/task1/q05.png)

**Answer: A** — System integrity = the system performs its intended function free from unauthorized manipulation.

### Q6
![Q6 snapshot](assets/task1/q06.png)

**Answer: C** — Availability = authorized users get timely access to systems and services.

### Q7
![Q7 snapshot](assets/task1/q07.png)

**Answer: A** — Authenticity = genuine, verifiable and trustworthy.

### Q8
![Q8 snapshot](assets/task1/q08.png)

**Answer: B** — Accountability = actions are traceable uniquely to an entity (supports non-repudiation, forensics).

### Q9
![Q9 snapshot](assets/task1/q09.png)

**Answer: C** — FIPS 199 impact levels: Low, Moderate, High; *High* = severe or catastrophic adverse effect.

### Q10
![Q10 snapshot](assets/task1/q10.png)

**Answer: C** — Security mechanisms conflict with usability/performance. The other options are inverted: attackers need only *one* flaw, defenders must cover *all*, and security is not a bolt-on.


## Part 1.2 The OSI Security Architecture (X.800)

### Q11
![Q11 snapshot](assets/task1/q11.png)

**Answer: B** — The OSI Security Architecture is ITU-T Recommendation X.800.

### Q12
![Q12 snapshot](assets/task1/q12.png)

**Answer: B** — X.800 gives a systematic framework for defining and standardizing security requirements.

### Q13
![Q13 snapshot](assets/task1/q13.png)

**Answer: D** — X.800 dimensions: attacks, services, mechanisms. Programming languages are not one.

### Q14
![Q14 snapshot](assets/task1/q14.png)

**Answer: B** — A mechanism is a process designed to detect, prevent or recover from an attack.

### Q15
![Q15 snapshot](assets/task1/q15.png)

**Answer: A** — A service is a processing/communication function that enhances system security and data transfers.


## Part 1.3 Security Attacks: Passive vs. Active

### Q16
![Q16 snapshot](assets/task1/q16.png)

**Answer: B** — A threat is a potential danger that may exploit a vulnerability.

### Q17
![Q17 snapshot](assets/task1/q17.png)

**Answer: C** — An attack is an intelligent, deliberate attempt to evade security services and violate policy.

### Q18
![Q18 snapshot](assets/task1/q18.png)

**Answer: C** — Passive attacks learn or use information without altering system resources.

### Q19
![Q19 snapshot](assets/task1/q19.png)

**Answer: B** — No data is modified, so nothing visibly changes; passive attacks are hard to detect.

### Q20
![Q20 snapshot](assets/task1/q20.png)

**Answer: A** — Because detection is hard, the focus is prevention, mainly encryption.

### Q21
![Q21 snapshot](assets/task1/q21.png)

**Answer: C** — Traffic analysis is passive; masquerade and replay are active; DoS is active.

### Q22
![Q22 snapshot](assets/task1/q22.png)

**Answer: B** — Even with encrypted payloads, length, frequency and patterns leak information.

### Q23
![Q23 snapshot](assets/task1/q23.png)

**Answer: A** — Release of message contents exposes the actual content (e.g., eavesdropping).

### Q24
![Q24 snapshot](assets/task1/q24.png)

**Answer: B** — Active attacks modify the data stream or create a false stream.

### Q25
![Q25 snapshot](assets/task1/q25.png)

**Answer: C** — Masquerade = one entity pretends to be another.

### Q26
![Q26 snapshot](assets/task1/q26.png)

**Answer: B** — Replay = capture a valid data unit and retransmit it for an unauthorized effect.

### Q27
![Q27 snapshot](assets/task1/q27.png)

**Answer: A** — Modification of messages = altering, delaying or reordering legitimate messages.

### Q28
![Q28 snapshot](assets/task1/q28.png)

**Answer: C** — Denial of service inhibits normal use or management of communication facilities.

### Q29
![Q29 snapshot](assets/task1/q29.png)

**Answer: B** — Active attacks cannot be absolutely prevented, so the goal is detection and recovery (from disruption/delay).


## Part 1.4 Security Services (X.800)

### Q30
![Q30 snapshot](assets/task1/q30.png)

**Answer: D** — The five X.800 service classes: authentication, access control, data confidentiality, data integrity, non-repudiation. Compression is not one.

### Q31
![Q31 snapshot](assets/task1/q31.png)

**Answer: B** — Peer entity authentication confirms the identity of the peer entity in an association.

### Q32
![Q32 snapshot](assets/task1/q32.png)

**Answer: A** — Data origin authentication confirms the source of a data unit.

### Q33
![Q33 snapshot](assets/task1/q33.png)

**Answer: A** — It does not protect against duplication or modification of data units (connectionless setting).

### Q34
![Q34 snapshot](assets/task1/q34.png)

**Answer: B** — Access control prevents unauthorized use of a resource.

### Q35
![Q35 snapshot](assets/task1/q35.png)

**Answer: A** — Data confidentiality protects data from unauthorized disclosure.

### Q36
![Q36 snapshot](assets/task1/q36.png)

**Answer: C** — Data integrity assures received data is exactly as sent (no modification, insertion, deletion, replay).

### Q37
![Q37 snapshot](assets/task1/q37.png)

**Answer: B** — Non-repudiation prevents sender or receiver from denying a transmitted message.

### Q38
![Q38 snapshot](assets/task1/q38.png)

**Answer: B** — Proof of origin and proof of delivery.


## Part 1.5 Security Mechanisms (X.800)

### Q39
![Q39 snapshot](assets/task1/q39.png)

**Answer: B** — Encipherment uses mathematical algorithms to make data unreadable.

### Q40
![Q40 snapshot](assets/task1/q40.png)

**Answer: B** — A digital signature lets the recipient prove the source and integrity of the data.

### Q41
![Q41 snapshot](assets/task1/q41.png)

**Answer: B** — Access-control mechanisms enforce permissions to resources.

### Q42
![Q42 snapshot](assets/task1/q42.png)

**Answer: A** — Checksums and hashes are data-integrity mechanisms.

### Q43
![Q43 snapshot](assets/task1/q43.png)

**Answer: A** — Authentication exchange = entities exchange credentials/information to prove identity.

### Q44
![Q44 snapshot](assets/task1/q44.png)

**Answer: B** — Traffic padding inserts dummy bits into the stream to frustrate traffic analysis.

### Q45
![Q45 snapshot](assets/task1/q45.png)

**Answer: B** — Routing control selects physically secure paths for sensitive data.

### Q46
![Q46 snapshot](assets/task1/q46.png)

**Answer: A** — Notarization uses a trusted third party to assure properties of an exchange.

### Q47
![Q47 snapshot](assets/task1/q47.png)

**Answer: A** — Pervasive mechanisms include trusted functionality, security labels, event detection, security audit trail, security recovery.

### Q48
![Q48 snapshot](assets/task1/q48.png)

**Answer: A** — Digital signatures support authentication, integrity and non-repudiation.

### Q49
![Q49 snapshot](assets/task1/q49.png)

**Answer: A** — Integrity mechanisms (MACs, hashes) support integrity and data-origin authentication.


## Part 1.6 Fundamental Security Design Principles

### Q50
![Q50 snapshot](assets/task1/q50.png)

**Answer: A** — Economy of mechanism: keep security measures as small and simple as possible.

### Q51
![Q51 snapshot](assets/task1/q51.png)

**Answer: B** — Fail-safe defaults: base access on permission, not exclusion.

### Q52
![Q52 snapshot](assets/task1/q52.png)

**Answer: B** — Default deny: access is refused unless explicitly granted.

### Q53
![Q53 snapshot](assets/task1/q53.png)

**Answer: A** — Complete mediation: every access is checked against access-control information.

### Q54
![Q54 snapshot](assets/task1/q54.png)

**Answer: B** — Open design: security must not depend on secrecy of the design or implementation (Kerckhoffs).

### Q55
![Q55 snapshot](assets/task1/q55.png)

**Answer: B** — Separation of privilege needs multiple privilege attributes for access.

### Q56
![Q56 snapshot](assets/task1/q56.png)

**Answer: A** — Multi-factor authentication is the textbook separation-of-privilege example.

### Q57
![Q57 snapshot](assets/task1/q57.png)

**Answer: B** — Least privilege: each process/user gets only the privileges needed for the task.

### Q58
![Q58 snapshot](assets/task1/q58.png)

**Answer: B** — Least common mechanism minimizes functions shared by different users.

### Q59
![Q59 snapshot](assets/task1/q59.png)

**Answer: B** — Psychological acceptability: security must not interfere unduly with users' work.

### Q60
![Q60 snapshot](assets/task1/q60.png)

**Answer: A** — Isolation separates public-access systems from critical resources.

### Q61
![Q61 snapshot](assets/task1/q61.png)

**Answer: B** — Encapsulation hides internal details behind specified interfaces.

### Q62
![Q62 snapshot](assets/task1/q62.png)

**Answer: A** — Modularity structures security functions as standalone, testable modules.

### Q63
![Q63 snapshot](assets/task1/q63.png)

**Answer: B** — Layering / defense in depth uses multiple overlapping protection approaches.


## Part 1.7 Attack Surfaces & Attack Trees

### Q64
![Q64 snapshot](assets/task1/q64.png)

**Answer: B** — The attack surface = the reachable and exploitable vulnerabilities of a system.

### Q65
![Q65 snapshot](assets/task1/q65.png)

**Answer: C** — Open ports, firewalls, routers and protocols form the network attack surface.

### Q66
![Q66 snapshot](assets/task1/q66.png)

**Answer: A** — Application code, web servers, DB listeners and APIs form the software attack surface.

### Q67
![Q67 snapshot](assets/task1/q67.png)

**Answer: C** — Phishing, social engineering and insiders form the human attack surface.

### Q68
![Q68 snapshot](assets/task1/q68.png)

**Answer: B** — An attack tree is a branching hierarchy of techniques for exploiting vulnerabilities.

### Q69
![Q69 snapshot](assets/task1/q69.png)

**Answer: B** — The root node is the security incident / attacker's goal.

### Q70
![Q70 snapshot](assets/task1/q70.png)

**Answer: B** — Children are sub-goals or methods that accomplish their parent.

### Q71
![Q71 snapshot](assets/task1/q71.png)

**Answer: B** — Nodes combine through AND and OR relationships.

### Q72
![Q72 snapshot](assets/task1/q72.png)

**Answer: B** — Attack trees guide systematic analysis and mitigation planning.


## Part 1.8 Model for Network Security

### Q73
![Q73 snapshot](assets/task1/q73.png)

**Answer: B** — Model participants: sender, receiver, trusted third party, opponent.

### Q74
![Q74 snapshot](assets/task1/q74.png)

**Answer: B** — The channel is an insecure medium.

### Q75
![Q75 snapshot](assets/task1/q75.png)

**Answer: B** — The trusted third party acts as arbiter or key distributor.

### Q76
![Q76 snapshot](assets/task1/q76.png)

**Answer: A** — Task 1: design an algorithm for the security-related transformation.

### Q77
![Q77 snapshot](assets/task1/q77.png)

**Answer: A** — Task 2: generate the secret information (e.g., key) used by the algorithm.

### Q78
![Q78 snapshot](assets/task1/q78.png)

**Answer: A** — Task 3: develop methods to distribute and share the secret information.

### Q79
![Q79 snapshot](assets/task1/q79.png)

**Answer: A** — Task 4: specify a protocol that uses the algorithm and secret information.
