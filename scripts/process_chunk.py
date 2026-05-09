import base64, os, sys, json, requests

def load_env():
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
    config = {}
    if os.path.exists(env_path):
        for line in open(env_path):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                config[k.strip()] = v.strip()
    return config

def process_chunk(chunk_path, output_dir):
    config = load_env()
    API_URL = config.get("API_URL", os.environ.get("API_URL", ""))
    TOKEN = config.get("TOKEN", os.environ.get("TOKEN", ""))

    with open(chunk_path, "rb") as f:
        file_data = base64.b64encode(f.read()).decode("ascii")

    payload = {
        "file": file_data, "fileType": 0,
        "useDocOrientationClassify": False,
        "useDocUnwarping": False,
        "useChartRecognition": False,
    }
    headers = {"Authorization": f"token {TOKEN}", "Content-Type": "application/json"}

    print(f"Sending {chunk_path} ({len(file_data)} bytes)...")
    for attempt in range(3):
        response = requests.post(API_URL, json=payload, headers=headers, timeout=120)
        if response.status_code == 200:
            break
        print(f"  Attempt {attempt+1} failed: {response.status_code}, retrying...")
    else:
        print(f"ERROR: All retries failed. Last: {response.status_code}")
        return None

    result = response.json()["result"]
    base_name = os.path.splitext(os.path.basename(chunk_path))[0]
    chunk_out = os.path.join(output_dir, base_name)
    os.makedirs(chunk_out, exist_ok=True)

    meta = {"pages": []}
    for i, res in enumerate(result["layoutParsingResults"]):
        text = res["markdown"]["text"]
        page_num = res.get("pageNumber", i)
        md_path = os.path.join(chunk_out, f"page_{page_num:04d}.md")
        with open(md_path, "w") as f:
            f.write(text)
        meta["pages"].append({"num": page_num, "md": os.path.abspath(md_path)})

        for img_path, img_url in res["markdown"]["images"].items():
            full = os.path.join(chunk_out, img_path)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            try:
                open(full, "wb").write(requests.get(img_url).content)
            except Exception as e:
                print(f"  WARN: img failed: {e}")

    with open(os.path.join(chunk_out, "meta.json"), "w") as f:
        json.dump(meta, f)

    print(f"Done: {chunk_path} -> {chunk_out}")
    return chunk_out

if __name__ == "__main__":
    process_chunk(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "output")
