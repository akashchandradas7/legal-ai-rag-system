import os
import requests

def main():
    data_dir = "data_bulk"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    # A few sample URLs from public legal document repositories (CUAD / RECAP style)
    # These are dummy/public URLs for demonstration of the bulk pipeline
    sample_urls = [
        "https://www.wipo.int/export/sites/www/sme/en/documents/pdf/nda.pdf",
        "https://www.treasury.gov/tigta/auditreports/2010reports/201040049fr.pdf",
        "https://www.justice.gov/sites/default/files/usao-edca/legacy/2012/03/01/Plea_Agreement_Final.pdf"
    ]

    print(f"Downloading {len(sample_urls)} demo documents to '{data_dir}' folder...")
    
    for i, url in enumerate(sample_urls):
        filename = os.path.join(data_dir, f"demo_doc_{i+1}.pdf")
        if os.path.exists(filename):
            print(f"Skipping {filename}, already exists.")
            continue
            
        print(f"Downloading: {url}")
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                with open(filename, 'wb') as f:
                    f.write(response.content)
                print(f"Saved to {filename}")
            else:
                print(f"Failed to download. HTTP Status: {response.status_code}")
        except Exception as e:
            print(f"Error downloading {url}: {e}")

    print("\nDownload complete. You can now run `python bulk_ingest.py` to ingest these files.")

if __name__ == "__main__":
    main()
