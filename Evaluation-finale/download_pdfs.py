import urllib.request
from pathlib import Path

# URLs of the 4 financial guides in Morocco
PDF_URLS = {
    "bkam_guide_grand_public.pdf": "https://www.bkam.ma/pedagogique/content/download/344251/2920093/BKAM_Guide_PEDA_0318_Web_VF.pdf",
    "ammc_guide_investisseur_circuits.pdf": "https://www.ammc.ma/sites/default/files/Guide%20de%20l%27investisseur%20-%20Nov%202020.pdf",
    "ammc_guide_instruments_financiers.pdf": "https://www.ammc.ma/sites/default/files/Guide%20de%20l%27investisseur%20-%20Comprendre%20les%20instruments%20financiers%20et%20leurs%20m%C3%A9canismes_0.pdf",
    "acaps_guide_assure.pdf": "https://www.acaps.ma/sites/default/files/acaps_guide_assure_vf.pdf",
}

PDF_DIR = Path(__file__).resolve().parent / "data" / "pdfs"

def main():
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    print("=== Downloading guides from BKAM, AMMC, and ACAPS ===")
    
    # Custom headers to avoid being blocked by security policies/WAFs
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
    }

    for name, url in PDF_URLS.items():
        dest = PDF_DIR / name
        if dest.exists():
            print(f"[{name}] already exists. Skipping download.")
            continue
        
        print(f"Downloading {name} from {url}...")
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req) as response:
                with open(dest, 'wb') as out_file:
                    out_file.write(response.read())
            print(f"[{name}] downloaded successfully.")
        except Exception as e:
            print(f"Failed to download {name}: {e}")

if __name__ == "__main__":
    main()
