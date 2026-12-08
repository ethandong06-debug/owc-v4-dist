#!/usr/bin/env python3
import base64, hashlib, json, os, re, subprocess, sys
from pathlib import Path

ROOT = Path.cwd()
REQ = ROOT / "v4-release-request.json"
PUB = bytes.fromhex("302a300506032b6570032100ffef8dfc9e818fe2a0b70c18c2f3b03608707e3d50464f40a355096f142881d5")

def run(cmd, **kw):
    print("+", " ".join(map(str, cmd)))
    return subprocess.run(cmd, check=True, **kw)

def verify(canonical, signature):
    Path("/tmp/v4-pub.der").write_bytes(PUB)
    Path("/tmp/v4-canon").write_bytes(canonical)
    Path("/tmp/v4-sig").write_bytes(signature)
    run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", "/tmp/v4-pub.der",
         "-keyform", "DER", "-rawin", "-in", "/tmp/v4-canon", "-sigfile", "/tmp/v4-sig"])

def main():
    r = json.loads(REQ.read_text(encoding="utf-8"))
    version, tag = str(r["version"]), str(r["tag"])
    sha, size, asset = str(r["sha256"]).lower(), int(r["size"]), str(r["asset_name"])
    if tag != "V" + version or not re.fullmatch(r"4\.\d+\.\d+", version):
        raise SystemExit("invalid version/tag")
    if not re.fullmatch(r"[0-9a-f]{64}", sha) or size <= 0 or size > 64 * 1024 * 1024:
        raise SystemExit("invalid sha256/size")
    if not asset.endswith(".tar.gz") or "/" in asset:
        raise SystemExit("invalid asset name")
    canonical = f"{version}\n{sha}\n{size}".encode()
    sig = base64.b64decode(r["signature"], validate=True)
    verify(canonical, sig)

    urls = [str(r.get("download_url") or r["pkg_url"])]
    for u in r.get("mirror_urls", []):
        if u not in urls:
            urls.append(u)
    target = ROOT / asset
    ok = False
    for u in urls:
        for extra in ([], ["--insecure"]):
            target.unlink(missing_ok=True)
            try:
                run(["curl", "-fL", "-4", "--http1.1", "--retry", "4", "--retry-all-errors",
                     "--connect-timeout", "30", "--max-time", "300", *extra, u, "-o", str(target)])
            except subprocess.CalledProcessError:
                continue
            if target.stat().st_size == size and hashlib.sha256(target.read_bytes()).hexdigest() == sha:
                ok = True
                break
        if ok:
            break
    if not ok:
        raise SystemExit("package download or hash verification failed")

    m = {"version": version, "url": str(r.get("download_url") or r["pkg_url"]),
         "sha256": sha, "size": size, "signature": r["signature"], "notes": r.get("notes", "")}
    if r.get("mirror_urls"):
        m["mirror_urls"] = r["mirror_urls"]
    if r.get("published_at"):
        m["published_at"] = r["published_at"]
    (ROOT / "v4-manifest.json").write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / "release-notes.txt").write_text(m["notes"] + "\n", encoding="utf-8")

    if "--dry-run" in sys.argv:
        print("dry run verified", version, size, sha)
        return 0

    repo = os.environ["GITHUB_REPOSITORY"]
    exists = subprocess.run(["gh", "release", "view", tag, "--repo", repo],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    if exists:
        raise SystemExit(f"release {tag} already exists")
    run(["gh", "release", "create", tag, asset, "--repo", repo, "--title", f"OWC V4 {version}",
         "--notes-file", str(ROOT / "release-notes.txt")])
    run(["gh", "release", "upload", tag, "v4-manifest.json", "--repo", repo, "--clobber"])
    run(["git", "config", "user.name", "owc-release-bot"])
    run(["git", "config", "user.email", "owc-release-bot@users.noreply.github.com"])
    run(["git", "add", "v4-manifest.json"])
    run(["git", "rm", "v4-release-request.json"])
    run(["git", "commit", "-m", f"release: v4 {version} signed manifest [skip publish]"])
    run(["git", "pull", "--rebase", "origin", "main"])
    run(["git", "push"])
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
