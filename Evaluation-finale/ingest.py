import sys
from src.vectorstore import build_vectorstore

def main():
    print("=== Constructing Vectorstore (Chroma DB) ===")
    try:
        db = build_vectorstore()
        print("Vectorstore constructed and persisted successfully.")
    except Exception as e:
        print(f"Error building vectorstore: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
