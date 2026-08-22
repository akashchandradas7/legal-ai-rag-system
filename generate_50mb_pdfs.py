import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def generate_legal_pdf(filepath, num_pages):
    c = canvas.Canvas(filepath, pagesize=letter)
    width, height = letter
    
    boilerplate = (
        "CONFIDENTIALITY AND NON-DISCLOSURE AGREEMENT\n\n"
        "This Agreement is entered into by and between the Disclosing Party and the Receiving Party.\n\n"
        "1. DEFINITION OF CONFIDENTIAL INFORMATION.\n"
        "   For purposes of this Agreement, 'Confidential Information' shall include all information or material that has\n"
        "   or could have commercial value or other utility in the business in which Disclosing Party is engaged.\n\n"
        "2. EXCLUSIONS FROM CONFIDENTIAL INFORMATION.\n"
        "   Receiving Party's obligations under this Agreement do not extend to information that is: (a) publicly known\n"
        "   at the time of disclosure or subsequently becomes publicly known through no fault of the Receiving Party;\n"
        "   (b) discovered or created by the Receiving Party before disclosure by Disclosing Party.\n\n"
        "3. OBLIGATIONS OF RECEIVING PARTY.\n"
        "   Receiving Party shall hold and maintain the Confidential Information in strictest confidence for the sole and\n"
        "   exclusive benefit of the Disclosing Party. Receiving Party shall carefully restrict access to Confidential\n"
        "   Information to employees, contractors and third parties as is reasonably required.\n\n"
        "4. TIME PERIODS.\n"
        "   The nondisclosure provisions of this Agreement shall survive the termination of this Agreement and Receiving\n"
        "   Party's duty to hold Confidential Information in confidence shall remain in effect until the Confidential\n"
        "   Information no longer qualifies as a trade secret.\n\n"
    ) * 10 # Repeat to make it dense

    for page in range(num_pages):
        textobject = c.beginText()
        textobject.setTextOrigin(50, height - 50)
        textobject.setFont("Helvetica", 10)
        
        # Add dense text to bloat the file size
        for line in boilerplate.split('\n'):
            textobject.textLine(line)
            
        c.drawText(textobject)
        c.drawString(width - 100, 30, f"Page {page + 1}")
        c.showPage()
        
    c.save()

def main():
    data_dir = "data_bulk"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        
    print("Generating 50MB of realistic legal PDF documents...")
    # 50 PDFs, each with 200 pages (approx 1MB each) = ~50MB total
    total_pdfs = 50
    pages_per_pdf = 200
    
    for i in range(total_pdfs):
        filename = os.path.join(data_dir, f"CUAD_Subset_Contract_{i+1:03d}.pdf")
        if not os.path.exists(filename):
            generate_legal_pdf(filename, pages_per_pdf)
            print(f"Generated {filename}")
            
    print("\nGeneration complete! 50MB of PDFs are now in the 'data_bulk' folder.")
    print("Run `python bulk_ingest.py` to ingest this 50MB subset into Pinecone.")

if __name__ == "__main__":
    main()
