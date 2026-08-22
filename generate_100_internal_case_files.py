import os
import shutil
import fitz  # PyMuPDF

CLIENTS = [
    "Apex Pharma Ltd", "Global TechCorp Solutions", "Nexus Financial Group", "BlueSky Shipping Co",
    "Titan Renewable Energy", "Horizon Real Estate Corp", "Vanguard Logistics", "Starlight Media Ltd",
    "Pinnacle Mining Partners", "Quantum Capital Ltd", "Evergreen Agrotech", "Crown Insurance Solutions",
    "Metro Infrastructure Corp", "Imperial Retail Chain", "Genesis AI Systems", "Summit Telecommunications",
    "Solaris Energy Partners", "Bayside Maritime Inc", "Crestview Holdings", "Trident Defense Corp"
]

CASE_TYPES = [
    ("Litigation Strategy Memo", "CONFIDENTIAL LITIGATION BRIEF & STRATEGY MEMORANDUM"),
    ("Due Diligence Audit", "INTERNAL CORPORATE DUE DILIGENCE & AUDIT REPORT"),
    ("Partner Legal Opinion", "CONFIDENTIAL LEGAL OPINION & RISK ASSESSMENT"),
    ("Settlement Negotiation Brief", "SETTLEMENT STRATEGY & MEDIATION DISCLOSURE BRIEF"),
    ("IP and Patent Dispute Brief", "INTELLECTUAL PROPERTY & PATENT INFRINGEMENT BRIEF"),
    ("Executive Employment Dispute", "INTERNAL HR INVESTIGATION & EXECUTIVE SEVERANCE RECORD"),
    ("Regulatory Compliance Audit", "REGULATORY COMPLIANCE & ANTITRUST AUDIT BRIEF"),
    ("M and A Advisory Brief", "MERGERS & ACQUISITION SHARE PURCHASE ADVISORY"),
    ("Commercial Lease Dispute", "COMMERCIAL REAL ESTATE & BREACH OF LEASE MEMORANDUM"),
    ("Shareholder Dispute Record", "SHAREHOLDER DISPUTE & BOARD DIRECTORS LIABILITY BRIEF")
]

LEAD_ATTORNEYS = [
    "Harrison, Senior Partner", "Cole, Managing Partner", "Adv. Rahat Chowdhury",
    "Adv. Sarah Jenkins", "Adv. Michael Ross", "Adv. Elena Rostova", "Adv. David Kim"
]

def get_unique_facts(i, client_name, ref_no):
    settlement_targets = [
        "$1.2M to $1.8M", "$3.5M to $4.2M", "$850,000 to $1.1M", "$5.0M to $6.5M",
        "$2.1M to $2.9M", "$450,000 to $700,000", "$10.5M to $12.0M", "$1.5M to $2.0M",
        "$600,000 to $900,000", "$8.0M to $9.5M"
    ]
    prob_success = ["78%", "85%", "64%", "92%", "71%", "88%", "62%", "81%", "75%", "89%"]
    clause_caps = ["$2.5 Million", "$5.0 Million", "$1.5 Million", "$10.0 Million", "$3.0 Million"]
    
    s_target = settlement_targets[(i - 1) % len(settlement_targets)]
    p_success = prob_success[(i - 1) % len(prob_success)]
    c_cap = clause_caps[(i - 1) % len(clause_caps)]
    
    return s_target, p_success, c_cap

def create_internal_pdf(filepath, file_num, case_type, client_name, attorney):
    doc = fitz.open()
    page = doc.new_page(width=595, height=842) # A4
    
    ref_no = f"HC-2024-INT-{file_num:03d}"
    s_target, p_success, c_cap = get_unique_facts(file_num, client_name, ref_no)
    
    # 1. Header Banner
    page.draw_rect(fitz.Rect(40, 25, 555, 65), color=(0.1, 0.15, 0.3), fill=(0.1, 0.15, 0.3))
    page.insert_textbox(
        fitz.Rect(50, 30, 545, 60),
        "HARRISON & COLE ATTORNEYS AT LAW\nSTRICTLY CONFIDENTIAL — INTERNAL LAW FIRM WORK PRODUCT",
        fontsize=9.5, fontname="helv", color=(1, 0.85, 0.4)
    )
    
    # 2. Metadata Box
    meta_rect = fitz.Rect(40, 72, 555, 150)
    page.draw_rect(meta_rect, color=(0.85, 0.85, 0.85), fill=(0.96, 0.97, 0.98))
    
    meta_text = (
        f"INTERNAL CASE REF: {ref_no} | CLIENT NAME: {client_name}\n"
        f"DOCUMENT TYPE: {case_type[0]} ({case_type[1]})\n"
        f"LEAD ATTORNEY: {attorney} | DATE OF FILING: 2024-11-15\n"
        f"SECURITY RATING: RESTRICTED ACCESS — FIRM PARTNERS ONLY"
    )
    page.insert_textbox(fitz.Rect(50, 78, 545, 144), meta_text, fontsize=8.5, fontname="helv", color=(0.1, 0.1, 0.1))
    
    # 3. Main Body Content (Drawing cleanly using line by line insertion)
    full_body_text = (
        f"1. EXECUTIVE CASE SUMMARY FOR {ref_no}:\n"
        f"This internal work product summarizes Harrison & Cole's legal position regarding client {client_name} under internal file reference {ref_no}. The primary legal issues involve commercial liability, risk mitigation, and strategic posture regarding dispute file {ref_no}. Our lead attorney {attorney} has prepared this brief following internal evidentiary review.\n\n"
        f"2. BACKGROUND FACTS & EVIDENTIARY RECORD FOR {client_name}:\n"
        f"In 2024, client {client_name} (Case Ref: {ref_no}) entered into commercial agreements regarding business operations. Subsequent internal audit for {ref_no} revealed exposure to contractual dispute claims. Document analysis confirms that Master Clause 14.2 specifies liquidated damages strictly capped at {c_cap}.\n\n"
        f"3. INTERNAL LEGAL STRATEGY & PARTNER RECOMMENDATIONS:\n"
        f"Based on precedent analysis and risk modeling for {client_name} ({ref_no}), Harrison & Cole recommends a 3-stage action plan:\n"
        f"- Stage 1: Issue formal notice of cure to opposing counsel within 14 business days.\n"
        f"- Stage 2: Engage in confidential mediation before filing formal arbitration.\n"
        f"- Stage 3: Prepare counter-claim alleging material breach and bad faith negotiations.\n\n"
        f"4. SETTLEMENT RANGE & PROBABILITY OF SUCCESS FOR {ref_no}:\n"
        f"Our internal risk assessment panel for case file {ref_no} ({client_name}) estimates a {p_success} probability of favorable settlement before trial. Recommended settlement target range is between {s_target}. Financial exposure above {c_cap} is deemed unlikely under existing liability waivers.\n\n"
        f"5. ATTORNEY WORK PRODUCT & PRIVILEGED NOTES:\n"
        f"All communications for case file {ref_no} regarding {client_name} are protected by Attorney-Client Privilege and Attorney Work Product Doctrine. Unauthorized distribution outside Harrison & Cole is strictly prohibited."
    )
    
    page.insert_textbox(fitz.Rect(40, 160, 555, 780), full_body_text, fontsize=9, fontname="helv", color=(0.1, 0.1, 0.1))

    # Footer
    page.insert_text((40, 810), f"Page 1 | Internal Work Product | {ref_no} | Client: {client_name} | Harrison & Cole", fontsize=8, fontname="helv", color=(0.4, 0.4, 0.4))

    doc.save(filepath)
    doc.close()

def main():
    data_dir = "data"
    
    if os.path.exists(data_dir):
        shutil.rmtree(data_dir)
    os.makedirs(data_dir, exist_ok=True)

    print("Generating 100 100% complete internal law firm PDF case files...")
    
    for i in range(1, 101):
        client = CLIENTS[(i - 1) % len(CLIENTS)]
        case_type = CASE_TYPES[(i - 1) % len(CASE_TYPES)]
        attorney = LEAD_ATTORNEYS[(i - 1) % len(LEAD_ATTORNEYS)]
        
        clean_type = case_type[0].replace(" ", "_")
        clean_client = client.replace(" ", "_")
        filename = f"HC_CaseFile_{i:03d}_{clean_client}_{clean_type}.pdf"
        filepath = os.path.join(data_dir, filename)
        
        create_internal_pdf(filepath, i, case_type, client, attorney)
        if i % 10 == 0 or i == 100:
            print(f"Generated {i}/100 complete internal PDFs: {filename}")

    print("\nSUCCESS: Successfully generated 100 complete internal law firm PDF files in 'data' directory!")

if __name__ == "__main__":
    main()
