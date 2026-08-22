import os
import fitz  # PyMuPDF

def create_pdf(filepath, title, content_paragraphs):
    doc = fitz.open()
    page = doc.new_page(width=595, height=842) # A4 size
    
    # Title
    rect_title = fitz.Rect(50, 40, 545, 80)
    page.insert_textbox(rect_title, title, fontsize=14, fontname="helv", color=(0, 0.2, 0.4))
    
    # Subtitle line
    sub = "Official Legal Reference & Precedent Document — Harrison & Cole Law Library\n" + ("_" * 75)
    rect_sub = fitz.Rect(50, 80, 545, 110)
    page.insert_textbox(rect_sub, sub, fontsize=9, fontname="helv", color=(0.4, 0.4, 0.4))
    
    y = 120
    for para in content_paragraphs:
        height_needed = len(para.split('\n')) * 15 + 20
        if y + height_needed > 780:
            page = doc.new_page(width=595, height=842)
            y = 50
            
        rect_para = fitz.Rect(50, y, 545, y + height_needed + 20)
        page.insert_textbox(rect_para, para, fontsize=10, fontname="helv", color=(0.1, 0.1, 0.1))
        y += height_needed + 10

    doc.save(filepath)
    doc.close()

def main():
    data_dir = "data"
    os.makedirs(data_dir, exist_ok=True)

    docs = [
        {
            "filename": "Penal_Code_1860_Criminal_Law_Sections.pdf",
            "title": "THE PENAL CODE 1860 — KEY STATUTORY SECTIONS & OFFENCES",
            "paragraphs": [
                "CHAPTER XVI — OFFENCES AFFECTING THE HUMAN BODY\nSECTION 299: CULPABLE HOMICIDE\nWhoever causes death by doing an act with the intention of causing death, or with the intention of causing such bodily injury as is likely to cause death, or with the knowledge that he is likely by such act to cause death, commits the offence of culpable homicide.",
                "SECTION 300: MURDER\nExcept in the cases hereinafter excepted, culpable homicide is murder, if the act by which the death is caused is done with the intention of causing death, or if it is done with the intention of causing such bodily injury as the offender knows to be likely to cause the death of the person to whom the harm is caused.",
                "SECTION 302: PUNISHMENT FOR MURDER\nWhoever commits murder shall be punished with death, or imprisonment for life, and shall also be liable to fine under the statutory jurisdiction of the court.",
                "CHAPTER XVII — OFFENCES AGAINST PROPERTY\nSECTION 378: THEFT\nWhoever, intending to take dishonestly any movable property out of the possession of any person without that person's consent, moves that property in order to such taking, is said to commit theft.",
                "SECTION 405: CRIMINAL BREACH OF TRUST\nWhoever, being in any manner entrusted with property, or with any dominion over property, dishonestly misappropriates or converts to his own use that property, or dishonestly uses or disposes of that property in violation of any direction of law, commits criminal breach of trust.",
                "SECTION 420: CHEATING AND DISHONESTLY INDUCING DELIVERY OF PROPERTY\nWhoever cheats and thereby dishonestly induces the person deceived to deliver any property to any person, or to make, alter or destroy the whole or any part of a valuable security, shall be punished with imprisonment of either description for a term which may extend to seven years, and shall also be liable to fine."
            ]
        },
        {
            "filename": "Contract_Law_1872_Breach_and_Remedies.pdf",
            "title": "THE CONTRACT ACT 1872 — BREACH OF CONTRACT & STATUTORY REMEDIES",
            "paragraphs": [
                "CHAPTER VI — OF THE CONSEQUENCES OF BREACH OF CONTRACT\nSECTION 73: COMPENSATION FOR LOSS OR DAMAGE CAUSED BY BREACH OF CONTRACT\nWhen a contract has been broken, the party who suffers by such breach is entitled to receive, from the party who has broken the contract, compensation for any loss or damage caused to him thereby, which naturally arose in the usual course of things from such breach, or which the parties knew, when they made the contract, to be likely to result from the breach of it.",
                "SECTION 74: COMPENSATION FOR BREACH OF CONTRACT WHERE PENALTY STIPULATED FOR\nWhen a contract has been broken, if a sum is named in the contract as the amount to be paid in case of such breach, or if the contract contains any other stipulation by way of penalty, the party complaining of the breach is entitled, whether or not actual damage or loss is proved to have been caused thereby, to receive from the party who has broken the contract reasonable compensation not exceeding the amount so named or, as the case may be, the penalty stipulated for.",
                "SECTION 75: PARTY RIGHTFULLY RESCINDING CONTRACT ENTITLED TO COMPENSATION\nA person who rightfully rescinds a contract is entitled to compensation for any damage which he has sustained through the non-fulfilment of the contract.",
                "CASE PRECEDENT: TechCorp Ltd vs Global Vendor Services (2024)\nHeld: Liquidated damages specified under contract clauses must represent a genuine pre-estimate of loss. Where the stipulated amount is extravagant or unconscionable, courts will reduce the award to actual proven damages under Section 74 of the Contract Act."
            ]
        },
        {
            "filename": "Code_of_Civil_Procedure_CPC_1908_Rules.pdf",
            "title": "CODE OF CIVIL PROCEDURE 1908 — SUMMARY JUDGMENT & INJUNCTIONS",
            "paragraphs": [
                "ORDER XXXIX — TEMPORARY INJUNCTIONS AND INTERLOCUTORY ORDERS\nRULE 1: CASES IN WHICH TEMPORARY INJUNCTION MAY BE GRANTED\nWhere in any suit it is proved by affidavit or otherwise—\n(a) that any property in dispute in a suit is in danger of being wasted, damaged or alienated by any party to the suit, or wrongfully sold in execution of a decree, or\n(b) that the defendant threatens, or intends, to remove or dispose of his property with a view to defrauding his creditors,\nthe Court may by order grant a temporary injunction to restrain such act, or make such other order for the purpose of staying and preventing the wasting, damaging, alienation, sale, removal or disposition of the property as the Court thinks fit.",
                "RULE 2: INJUNCTION TO RESTRAIN REPETITION OR CONTINUANCE OF BREACH\nIn any suit for restraining the defendant from committing a breach of contract or other injury of any kind, whether compensation is claimed in the suit or not, the plaintiff may, at any time after the commencement of the suit, apply to the Court for a temporary injunction.",
                "CASE PRECEDENT: Standard Injunction Principles — Three-Prong Test\n1. Prima facie case in favor of the applicant.\n2. Balance of convenience favoring the issuance of restraint.\n3. Irreparable injury that cannot be adequately compensated by monetary damages."
            ]
        },
        {
            "filename": "Labor_Law_and_Employment_Contract_Standards.pdf",
            "title": "EMPLOYMENT & LABOR LAW STANDARDS — TERMINATION AND NDAs",
            "paragraphs": [
                "CLAUSE 1: NON-DISCLOSURE AND CONFIDENTIALITY\nEmployees and executives are strictly prohibited from disclosing proprietary client records, trade secrets, financial models, or internal communications to third parties during or after the tenure of employment.",
                "CLAUSE 2: TERMINATION OF EMPLOYMENT & SEVERANCE\nEither party may terminate the employment contract by providing 30 days written notice or payment of salary in lieu of notice. Termination for gross misconduct, breach of trust, or fraud may be executed with immediate effect following a formal show-cause enquiry.",
                "CLAUSE 3: RESTRICTIVE COVENANTS & NON-COMPETE\nAny non-compete clause restricting a former employee from practicing their trade or profession must be reasonable in geographical scope and duration. Restraints that fully impede a worker's livelihood are void under restraint of trade provisions.",
                "CASE PRECEDENT: Jane Smith vs National Enterprise Corp (2023)\nHeld: Severance pay must be calculated based on completed years of service. Failure to provide mandatory 30-day notice entitles the employee to full salary indemnity for the notice period."
            ]
        },
        {
            "filename": "Constitutional_Law_and_Supreme_Court_Precedents.pdf",
            "title": "CONSTITUTIONAL LAW & SUPREME COURT BAIL PRECEDENTS",
            "paragraphs": [
                "ARTICLE 31: PROTECTION OF RIGHT TO LIFE AND PERSONAL LIBERTY\nNo action detrimental to the life, liberty, body, reputation or property of any person shall be taken except in accordance with law.",
                "ARTICLE 32: ENFORCEMENT OF FUNDAMENTAL RIGHTS (WRIT JURISDICTION)\nThe High Court Division shall have power to issue directions or orders, including writs in the nature of Habeas Corpus, Mandamus, Prohibition, Quo Warranto, and Certiorari.",
                "SUPREME COURT BAIL BENCHMARK DIRECTIVES:\n1. Bail is the rule and refusal is the exception, provided the accused does not pose a flight risk or tamper with evidence.\n2. In non-bailable offences, court must consider length of custody, gravity of charge, and health conditions of the petitioner.\n3. Anticipatory bail may be granted under Section 498 where there is reasonable apprehension of arrest due to political or malicious enmity."
            ]
        }
    ]

    for d in docs:
        filepath = os.path.join(data_dir, d["filename"])
        create_pdf(filepath, d["title"], d["paragraphs"])
        print(f"Created legal PDF: {filepath}")

if __name__ == "__main__":
    main()
