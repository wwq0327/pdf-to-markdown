import fitz, os, sys

def split_pdf(pdf_path, chunk_size=30, output_dir="chunks"):
    doc = fitz.open(pdf_path)
    total = len(doc)
    os.makedirs(output_dir, exist_ok=True)
    count = 0
    for start in range(0, total, chunk_size):
        end = min(start + chunk_size, total)
        new_doc = fitz.open()
        for i in range(start, end):
            new_doc.insert_pdf(doc, from_page=i, to_page=i)
        path = os.path.join(output_dir, f"chunk_{start:04d}-{end:04d}.pdf")
        new_doc.save(path)
        new_doc.close()
        count += 1
        print(f"Created: {path} (pages {start+1}-{end})")
    doc.close()
    print(f"Total chunks: {count}")

if __name__ == "__main__":
    split_pdf(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 30, sys.argv[3] if len(sys.argv) > 3 else "chunks")
