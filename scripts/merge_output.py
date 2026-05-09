import os, json, sys, re

def merge_output(output_dir, merged_path):
    all_pages = []
    for chunk_name in sorted(os.listdir(output_dir)):
        chunk_dir = os.path.join(output_dir, chunk_name)
        if not os.path.isdir(chunk_dir):
            continue
        m = re.match(r'chunk_(\d{4})-(\d{4})', chunk_name)
        if not m:
            continue
        offset = int(m.group(1))
        meta_path = os.path.join(chunk_dir, "meta.json")
        if not os.path.exists(meta_path):
            continue
        meta = json.load(open(meta_path))
        for page in meta["pages"]:
            page["abs_num"] = offset + page["num"]
        all_pages.extend(meta["pages"])

    all_pages.sort(key=lambda p: p["abs_num"])
    os.makedirs(os.path.dirname(merged_path) or ".", exist_ok=True)
    with open(merged_path, "w") as out:
        for page in all_pages:
            out.write(open(page["md"]).read() + "\n\n")

    print(f"Merged {len(all_pages)} pages into {merged_path}")

if __name__ == "__main__":
    merge_output(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "output/merged.md")
