# Practical 03: Ethical Issues in Digital Forensics Investigation (Case Study)

## Aim
Analyze a real-world digital forensics case where significant ethical issues arose and prepare an analysis report covering the ethical norms involved and how the situation should be managed ethically.

## Course Outcome
CO2 - Apply various Digital Forensic Investigation Models.

## Selected Real-World Case
**FBI vs. Apple — San Bernardino iPhone Encryption Dispute (2015–2016)**

## Case Summary
Following the December 2015 San Bernardino attack, investigators recovered a work-issued iPhone 5c locked with a passcode and auto-erase protection after 10 failed attempts. The FBI obtained a court order requesting Apple to build custom firmware disabling passcode retry limits and delays so investigators could unlock the device. Apple contested the order, arguing that creating a backdoor would undermine encryption security for millions of law-abiding users worldwide.

## Ethical Analysis

### 1. Ethical Issues Involved
- **Individual Privacy vs. Public Safety**: Balancing the urgent need to investigate a severe crime against protecting the privacy and data security of millions of citizens.
- **Creation of Systemic Vulnerabilities**: Building custom bypass software creates a reusable tool that could leak or be abused by malicious actors or authoritarian regimes.
- **Scope and Precedent**: Compelling a private technology vendor to weaken its own security architecture sets a far-reaching legal and ethical precedent beyond a single case.

### 2. Handling Procedure Followed by Investigators
- Investigators initially changed the linked iCloud password while attempting access, which inadvertently prevented automatic cloud backup of recent device data.
- Investigators pursued legal authorization through a federal court order under the All Writs Act rather than acting outside judicial review.
- Eventually, the FBI withdrew the court request after obtaining access through a separate third-party technical method.

### 3. Evaluation Against Professional Ethical Norms
- **Strengths**: Investigators sought formal warrants and judicial oversight, preserving legal admissibility and chain of custody.
- **Shortcomings**: Changing the iCloud password before full forensic consultation violated the core forensic rule of **not altering digital evidence or preventing potential data recovery**.

### 4. Recommended Ethical Guidelines
1. Always consult certified digital forensic specialists before interacting with seized devices or linked cloud accounts to avoid evidence alteration.
2. Exhaust lawfully available, least-intrusive evidence sources (carrier records, existing cloud backups, Faraday storage) before requesting systemic security compromises.
3. Uphold transparency, proportionality, and strict adherence to court-authorized scope.
4. Maintain objectivity and document every action taken on digital evidence, including errors.

## Conclusion
Digital forensic investigators must balance investigative urgency with strict adherence to evidence preservation rules, legal authorization, and broader societal security. Proper pre-handling protocols and proportionate legal processes protect both case integrity and public trust.
