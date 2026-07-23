#!/usr/bin/env python3
"""Convert PDFs to Markdown via LlamaParse, with pdftotext fallback.

Usage:  python3 llamaparse_convert.py <file.pdf> [file2.pdf ...]
        python3 llamaparse_convert.py --all <dir>

Writes <stem>.md beside each PDF. Skips PDFs whose .md already exists.
"""
import os
import sys
import glob
import time
import json
import subprocess
import urllib.request
import mimetypes

API_KEY = os.environ.get(
    "LLAMA_CLOUD_API_KEY",
    "llx-xME9b9rG8ciQtLy2CHSWn8EuHZnIGfRIzvJ05zKk7vCj94Sl",
)
BASE = "https://api.cloud.llamaindex.ai/api/v1/parsing"
HDR = {"Authorization": f"Bearer {API_KEY}", "accept": "application/json"}


def _multipart(fields, filepath):
    """Build a multipart/form-data body containing filepath plus scalar fields."""
    boundary = "----llamaparse" + str(int(time.time() * 1000))
    body = b""
    for k, v in fields.items():
        body += (
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n"
        ).encode()
    fname = os.path.basename(filepath)
    ctype = mimetypes.guess_type(fname)[0] or "application/pdf"
    with open(filepath, "rb") as fh:
        data = fh.read()
    body += (
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; "
        f"filename=\"{fname}\"\r\nContent-Type: {ctype}\r\n\r\n"
    ).encode()
    body += data + f"\r\n--{boundary}--\r\n".encode()
    return body, f"multipart/form-data; boundary={boundary}"


def _req(url, data=None, headers=None, method=None):
    r = urllib.request.Request(url, data=data, method=method)
    for k, v in {**HDR, **(headers or {})}.items():
        r.add_header(k, v)
    with urllib.request.urlopen(r, timeout=180) as resp:
        return resp.read().decode("utf-8", "replace")


def llamaparse(pdf):
    fields = {
        "parse_mode": "parse_page_with_agent",
        "model": "openai-gpt-4-1-mini",
        "high_res_ocr": "true",
        "outlined_table_extraction": "true",
        "output_tables_as_HTML": "false",
        "adaptive_long_table": "true",
    }
    body, ctype = _multipart(fields, pdf)
    raw = _req(f"{BASE}/upload", data=body, headers={"Content-Type": ctype})
    job = json.loads(raw)["id"]
    for _ in range(150):
        time.sleep(4)
        st = json.loads(_req(f"{BASE}/job/{job}"))["status"]
        if st in ("SUCCESS", "COMPLETED"):
            return _req(f"{BASE}/job/{job}/result/markdown")
        if st in ("ERROR", "FAILED", "CANCELED"):
            raise RuntimeError(f"LlamaParse job {job} -> {st}")
    raise TimeoutError(f"LlamaParse job {job} timed out")


def pdftotext(pdf):
    out = pdf[:-4] + ".txt"
    subprocess.run(["pdftotext", "-layout", pdf, out], check=True)
    with open(out, encoding="utf-8", errors="replace") as fh:
        txt = fh.read()
    os.remove(out)
    return txt


def convert(pdf):
    md = pdf[:-4] + ".md"
    if os.path.exists(md) and os.path.getsize(md) > 2000:
        return f"SKIP (exists) {md}"
    try:
        text = llamaparse(pdf)
        tag = "llamaparse"
    except Exception as e:
        try:
            raw = llamaparse.__doc__  # noqa
            text = pdftotext(pdf)
            tag = f"pdftotext-fallback (llamaparse failed: {e})"
        except Exception as e2:
            return f"FAIL {pdf}: {e} | {e2}"
    if isinstance(text, str) and text.strip().startswith("{"):
        try:
            j = json.loads(text)
            text = (
                j.get("markdown")
                or "\n\n".join(p.get("md", "") for p in j.get("pages", []))
                or text
            )
        except Exception:
            pass
    with open(md, "w", encoding="utf-8") as fh:
        fh.write(text)
    return f"OK [{tag}] {md} ({len(text)} chars)"


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--all":
        targets = sorted(glob.glob(os.path.join(args[1], "*.pdf")))
    else:
        targets = args
    for p in targets:
        print(convert(p), flush=True)
