from dataclasses import dataclass


@dataclass(frozen=True)
class LegalTopic:
    name: str
    keywords: tuple[str, ...]
    simple_explanation: str
    safety_steps: tuple[str, ...]
    legal_sections: tuple[str, ...]


LEGAL_TOPICS = (
    LegalTopic(
        name="financial_cyber_fraud",
        keywords=(
            "upi",
            "bank",
            "account",
            "credit card",
            "debit card",
            "otp",
            "kyc",
            "refund",
            "payment",
            "wallet",
            "investment",
            "trading",
            "loan app",
            "net banking",
            "phishing",
            "fraud",
            "money",
            "transaction",
            "qr code",
        ),
        simple_explanation=(
            "This appears to be a cyber-enabled financial fraud. In simple terms, someone may have "
            "used deception, impersonation, or stolen credentials to make you transfer money or to "
            "access your bank or payment account."
        ),
        safety_steps=(
            "Call 1930 immediately if money moved from your account. Fast reporting can help banks and intermediaries try to freeze funds.",
            "Report the incident on the National Cyber Crime Reporting Portal: https://cybercrime.gov.in.",
            "Inform your bank, card issuer, UPI app, or wallet provider immediately and ask them to block or secure the account.",
            "Change banking passwords, UPI PIN, email password, and enable two-factor authentication.",
            "Keep screenshots, transaction IDs, phone numbers, URLs, and messages as evidence.",
        ),
        legal_sections=(
            "Information Technology Act, 2000: Section 66C (identity theft).",
            "Information Technology Act, 2000: Section 66D (cheating by personation using computer resources).",
            "Bharatiya Nyaya Sanhita, 2023: Section 318 (cheating).",
            "Bharatiya Nyaya Sanhita, 2023: Section 319 (cheating by personation).",
            "Bharatiya Nyaya Sanhita, 2023: Section 308 (extortion), where threats/coercion were used.",
        ),
    ),
    LegalTopic(
        name="identity_theft_or_account_takeover",
        keywords=(
            "identity",
            "aadhaar",
            "pan",
            "sim swap",
            "email hacked",
            "gmail hacked",
            "whatsapp hacked",
            "instagram hacked",
            "facebook hacked",
            "account hacked",
            "password",
            "login",
            "impersonation",
        ),
        simple_explanation=(
            "This appears to involve identity theft or unauthorized account access. In simple terms, "
            "someone may have stolen your credentials, misused your identity, or taken control of your digital account."
        ),
        safety_steps=(
            "Change the password of the affected account and the linked email account immediately.",
            "Log out from all active sessions and enable two-factor authentication.",
            "Contact the platform or service provider and report unauthorized access or impersonation.",
            "Preserve login alerts, device information, IP alerts, messages, and screenshots.",
            "If financial details or KYC documents were exposed, also alert your bank and report at https://cybercrime.gov.in.",
        ),
        legal_sections=(
            "Information Technology Act, 2000: Section 66C (identity theft).",
            "Information Technology Act, 2000: Section 66D (cheating by personation using computer resources), if the stolen identity was used to deceive others.",
            "Information Technology Act, 2000: Section 66 (computer-related offences), depending on unauthorized access and misuse.",
            "Bharatiya Nyaya Sanhita, 2023: Section 319 (cheating by personation), where impersonation is involved.",
        ),
    ),
    LegalTopic(
        name="sextortion_or_online_blackmail",
        keywords=(
            "blackmail",
            "morphed photo",
            "nude",
            "video call",
            "sextortion",
            "threat",
            "private photo",
            "private video",
            "viral",
            "leak",
            "intimate",
            "extortion",
        ),
        simple_explanation=(
            "This looks like sextortion, blackmail, or privacy abuse. In simple terms, someone may be "
            "using your private images, videos, or chats to threaten, shame, or force you to pay money or comply."
        ),
        safety_steps=(
            "Do not pay the offender and do not continue the threat conversation unless needed to preserve evidence.",
            "Take screenshots of usernames, payment requests, links, and threatening messages.",
            "Block the offender after preserving evidence and report the account on the platform.",
            "Report urgently at https://cybercrime.gov.in and, if there is immediate danger, contact local police.",
            "Ask trusted contacts not to engage with fake or threatening accounts using your identity.",
        ),
        legal_sections=(
            "Information Technology Act, 2000: Section 66E (violation of privacy).",
            "Information Technology Act, 2000: Sections 67 / 67A / 67B, where obscene, sexually explicit, or child sexual abuse material is published or transmitted.",
            "Bharatiya Nyaya Sanhita, 2023: Section 308 (extortion), if threats are used to obtain money or acts.",
            "Bharatiya Nyaya Sanhita, 2023: Section 351 (criminal intimidation).",
            "Bharatiya Nyaya Sanhita, 2023: Sections 77 and 78 (voyeurism and stalking), depending on facts.",
        ),
    ),
    LegalTopic(
        name="job_scam",
        keywords=(
            "job",
            "recruitment",
            "interview fee",
            "registration fee",
            "work from home",
            "part time",
            "task scam",
            "telegram job",
            "freelance",
        ),
        simple_explanation=(
            "This looks like a job or task scam. In simple terms, someone may have offered fake employment, "
            "fake earnings, or fake recruitment and then asked for money, data, or repeated deposits."
        ),
        safety_steps=(
            "Stop sending money and stop sharing OTPs, KYC documents, or remote-access permissions.",
            "Keep the job ad, recruiter profile, chats, offer letter, payment proof, and website link as evidence.",
            "Report financial loss quickly through 1930 and https://cybercrime.gov.in.",
            "Verify the company independently using its official website, official email domain, and public contact details.",
            "Warn your bank if you shared banking or card details.",
        ),
        legal_sections=(
            "Information Technology Act, 2000: Section 66D (cheating by personation using computer resources).",
            "Bharatiya Nyaya Sanhita, 2023: Section 318 (cheating).",
            "Bharatiya Nyaya Sanhita, 2023: Section 319 (cheating by personation), if fake recruiter/company identity was used.",
            "Bharatiya Nyaya Sanhita, 2023: Section 351 (criminal intimidation), if threats were made.",
        ),
    ),
    LegalTopic(
        name="online_harassment_or_stalking",
        keywords=(
            "stalking",
            "harassment",
            "abuse",
            "follow",
            "monitoring",
            "fake profile",
            "defamation",
            "morphing",
            "bullying",
        ),
        simple_explanation=(
            "This appears to be online harassment, stalking, or targeted abuse. In simple terms, "
            "someone may be repeatedly monitoring, threatening, humiliating, or misusing your identity online."
        ),
        safety_steps=(
            "Preserve screenshots, profile URLs, messages, timestamps, and witness details.",
            "Tighten privacy settings, review connected devices, and change passwords if account misuse is suspected.",
            "Block and report the abusive profile on the platform.",
            "If there is real-world threat or repeated intimidation, report at https://cybercrime.gov.in and contact local police.",
            "Inform trusted family or colleagues if impersonation or reputation harm is ongoing.",
        ),
        legal_sections=(
            "Information Technology Act, 2000: Section 66C (identity theft), where fake-profile misuse of credentials or unique identifiers exists.",
            "Information Technology Act, 2000: Section 66E (violation of privacy), where private images are captured or shared without consent.",
            "Bharatiya Nyaya Sanhita, 2023: Section 351 (criminal intimidation).",
            "Bharatiya Nyaya Sanhita, 2023: Section 78 (stalking).",
            "Bharatiya Nyaya Sanhita, 2023: Section 79 (insulting modesty), where relevant to women-targeted abuse.",
        ),
    ),
)


def detect_legal_topic(issue_text: str) -> LegalTopic:
    text = issue_text.lower()
    best_topic = LEGAL_TOPICS[0]
    best_score = -1

    for topic in LEGAL_TOPICS:
        score = sum(1 for keyword in topic.keywords if keyword in text)
        if score > best_score:
            best_score = score
            best_topic = topic

    return best_topic


def build_legal_support_response(issue_text: str) -> str:
    topic = detect_legal_topic(issue_text)

    safety_lines = "\n".join(f"{index}. {step}" for index, step in enumerate(topic.safety_steps, start=1))
    law_lines = "\n".join(f"- {section}" for section in topic.legal_sections)

    return (
        "This is general legal information for India, not a substitute for advice from a licensed lawyer.\n\n"
        f"What your issue appears to be:\n{topic.simple_explanation}\n\n"
        f"What you should do now:\n{safety_lines}\n\n"
        f"Likely relevant Indian laws and sections:\n{law_lines}\n\n"
        "If you tell me more facts such as how contact happened, whether money was lost, which platform/app was used, "
        "and whether threats or private images were involved, I can explain the issue more clearly and narrow the relevant sections."
    )
