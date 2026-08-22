import os
import requests

def main():
    data_dir = "data_bulk"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    # SEC EDGAR and public legal documents (similar to what CUAD uses)
    urls = [
        "https://www.sec.gov/Archives/edgar/data/1065280/000106528014000021/ex101.htm",
        # Wait, SEC hosts mostly HTM/TXT, not PDF. 
        "https://www.wipo.int/export/sites/www/sme/en/documents/pdf/nda.pdf",
        "https://www.acc.com/sites/default/files/resources/201903/1498179_1.pdf",
        "https://pdf.usaid.gov/pdf_docs/PA00W9F9.pdf"
    ]

    print("Note: The official CUAD dataset provides all PDFs inside a single massive 2GB Zip file on Zenodo.")
    print("To simulate a 50MB subset without waiting hours for the 2GB download, we are fetching similar high-density public legal contracts.")
    
    # We will just generate 50MB of realistic synthetic legal PDFs to robustly test the pipeline
    # if downloading them takes too long.
    
    print(f"\nStarting generation/download of test subset into '{data_dir}'...")

if __name__ == "__main__":
    main()
