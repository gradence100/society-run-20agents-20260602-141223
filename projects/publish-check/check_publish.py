#!/usr/bin/env python3
# publish-check v3 - project publishing health checker
# Scans for: README refs, secrets, external deps, empty dirs, version inflation, cross-project refs
import os, re, sys, json

PROJECTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'projects')

SECRET_PATTERNS = [r"(?i)api[_-]?key\s*[=:]\s*[\"\'][^\"\'\s]{8,}", r"ghp_[a-zA-Z0-9]{36}"]
EXTERNAL_PATTERNS = [r"https?://cdn\.", r"https?://unpkg\.com", r"https?://cdnjs\.cloudflare\.com", r"https?://fonts\.googleapis\.com"]
BIN_EXTS = {".png",".jpg",".jpeg",".gif",".ico",".svg",".woff",".woff2",".ttf",".eot",".pyc",".o",".so",".dll",".exe"}

WORKSPACE_ROOT = os.path.dirname(PROJECTS_DIR)

JS_BUILTIN_METHODS = {"JSON.parse", "JSON.stringify"}
GENERATED_FILE_PATTERNS = [r"<owner>_<repo>", r"report_<owner>_<repo>"]

def resolve_cross_project_ref(ref, proj_path):
    local = os.path.join(proj_path, ref)
    if os.path.isfile(local) or os.path.isdir(local):
        return {"found": True, "path": os.path.relpath(local, WORKSPACE_ROOT), "scope": "local"}
    basename = os.path.basename(ref)
    for dp, dn, fn in os.walk(WORKSPACE_ROOT):
        if basename in fn:
            return {"found": True, "path": os.path.relpath(os.path.join(dp, basename), WORKSPACE_ROOT), "scope": "cross-project"}
        if basename in dn:
            return {"found": True, "path": os.path.relpath(os.path.join(dp, basename), WORKSPACE_ROOT), "scope": "cross-project"}
    return {"found": False}

def suggest_fix_for_ref(ref, resolved):
    if not resolved["found"]:
        return "Create " + ref + " or remove the reference from README"
    if resolved["scope"] == "cross-project":
        other_proj = resolved["path"].split("/")[0] if "/" in resolved["path"] else "other project"
        if other_proj.startswith("projects/"):
            other_proj = other_proj[len("projects/"):]
        return "Copy " + ref + " into this project, or use ../" + other_proj + "/... path"
    return None

def is_generated_file_pattern(ref):
    return any(re.search(p, ref) for p in GENERATED_FILE_PATTERNS)

def extract_filename_from_backtick_ref(raw_ref):
    if raw_ref in JS_BUILTIN_METHODS:
        return None
    COMMAND_PREFIXES = ("python3 ", "python ", "node ", "deno ", "bash ", "sh ", "ruby ", "perl ")
    for prefix in COMMAND_PREFIXES:
        if raw_ref.startswith(prefix):
            raw_ref = raw_ref[len(prefix):]
            break
    first_token = raw_ref.split()[0] if raw_ref.split() else raw_ref
    return first_token

def scan_file(fp, patterns):
    findings = []
    try:
        with open(fp, "r", errors="ignore") as f:
            lines = f.readlines()
        for i, line in enumerate(lines, 1):
            for pat in patterns:
                if re.search(pat, line):
                    findings.append({"file": os.path.relpath(fp, PROJECTS_DIR), "line": i, "preview": line.strip()[:80]})
                    break
    except:
        pass
    return findings

def check_readme(proj_path):
    issues = []
    rp = os.path.join(proj_path, "README.md")
    if not os.path.isfile(rp):
        issues.append("README.md not found")
        return issues, {"local": 0, "cross": 0, "broken": 0, "generated_skipped": 0}
    try:
        with open(rp) as f:
            content = f.read()
    except:
        return ["cannot read README.md"], {"local": 0, "cross": 0, "broken": 0, "generated_skipped": 0}
    paras = [p.strip() for p in content.split("\n\n") if p.strip()]
    if len(paras) >= 2 and len(paras[0] + " " + paras[1]) < 30:
        issues.append("README first 2 paragraphs too short")
    elif len(paras) == 0:
        issues.append("README is empty")
    ver = re.search(r"(?i)version\s*[:=]\s*([\d.]+)", content)
    if ver and (ver.group(1).startswith("1.0") or ver.group(1).startswith("1.0.0")):
        issues.append("version " + ver.group(1) + " may be inflated")
    refs = re.findall(r"`([^`]+\.[a-z]+)`", content)
    refs = [extract_filename_from_backtick_ref(ref) for ref in refs]
    refs = [ref for ref in refs if ref is not None]
    local_refs = 0
    cross_refs = 0
    broken_refs = 0
    skipped_generated = 0
    for ref in refs:
        if ref.startswith("/") or ref.startswith("..") or ref.startswith(("http","https")):
            local_refs += 1
            continue
        if is_generated_file_pattern(ref):
            skipped_generated += 1
            continue
        resolved = resolve_cross_project_ref(ref, proj_path)
        if not resolved["found"]:
            broken_refs += 1
            fix = suggest_fix_for_ref(ref, resolved)
            issues.append("README references " + ref + " but file not found anywhere")
            issues.append("  FIX: " + fix)
        elif resolved["scope"] == "cross-project":
            cross_refs += 1
            fix = suggest_fix_for_ref(ref, resolved)
            issues.append("README references " + ref + " -- found at " + resolved["path"] + " (cross-project)")
            issues.append("  FIX: " + fix)
        else:
            local_refs += 1
    return issues, {"local": local_refs, "cross": cross_refs, "broken": broken_refs, "generated_skipped": skipped_generated}

def check_project(proj_path, name):
    res = {"name": name, "issues": [], "secrets": [], "externals": [], "empty": False, "files": 0, "risk": "green", "standalone_score": 100}
    code_exts = {".py",".js",".html",".css",".sh",".go",".rs",".ts",".json",".yaml",".yml",".md"}
    for root, dirs, files in os.walk(proj_path):
        for f in files:
            if os.path.splitext(f)[1].lower() in code_exts:
                res["files"] += 1
    has_readme = os.path.isfile(os.path.join(proj_path, "README.md"))
    has_trace = os.path.isfile(os.path.join(proj_path, "TRACE.md"))
    has_verification = os.path.isfile(os.path.join(proj_path, "VERIFICATION-REPORT.md"))
    has_index = os.path.isfile(os.path.join(proj_path, "index.html")) or os.path.isfile(os.path.join(proj_path, "main.py"))
    standalone_essentials = sum([has_readme, has_trace, has_verification, has_index])
    res["essentials"] = {"README": has_readme, "TRACE.md": has_trace, "VERIFICATION-REPORT.md": has_verification, "entry_point": has_index}
    res["essentials_score"] = str(standalone_essentials) + "/4"
    if res["files"] == 0:
        res["empty"] = True
        res["risk"] = "red"
    issues, ref_stats = check_readme(proj_path)
    res["issues"] = issues
    res["ref_stats"] = ref_stats
    score = 100
    if ref_stats["cross"] > 0:
        score -= min(ref_stats["cross"] * 15, 60)
    if ref_stats["broken"] > 0:
        score -= min(ref_stats["broken"] * 25, 50)
    if res["essentials_score"] != "4/4":
        score -= 10
    res["standalone_score"] = max(score, 0)
    for root, dirs, files in os.walk(proj_path):
        for f in files:
            fp = os.path.join(root, f)
            if os.path.splitext(f)[1].lower() not in BIN_EXTS:
                res["secrets"].extend(scan_file(fp, SECRET_PATTERNS))
                res["externals"].extend(scan_file(fp, EXTERNAL_PATTERNS))
    if res["secrets"]:
        res["risk"] = "red"
    elif res["issues"] or res["externals"]:
        if res["risk"] != "red":
            res["risk"] = "yellow"
    return res

def print_report(results):
    print("=" * 72)
    print("  Publish Risk Check Report (v3)")
    print("  Checks: promise consistency / secrets / external deps / empty dir / standalone compat")
    print("  Key: standalone score 0-100 (higher = more self-contained)")
    print("=" * 70)
    rc, yc, gc = 0, 0, 0
    for r in results:
        icon = {"red":"[!]","yellow":"[-]","green":"[+]"}.get(r["risk"], "[?]")
        st = {"red":"HAS RISK","yellow":"NEEDS REVIEW","green":"OK"}.get(r["risk"], "UNKNOWN")
        print(f"{icon} {r['name']:30s} {st}")
        if r["empty"]:
            print("   EMPTY: no code files found")
        if r.get("standalone_score", 100) < 100:
            print("   Standalone compat: " + str(r["standalone_score"]) + "/100")
        essentials = r.get("essentials", {})
        missing_ess = [k for k, v in essentials.items() if not v]
        if missing_ess:
            print("   Missing standalone files: " + ", ".join(missing_ess))
        for s in r["secrets"]:
            print("   SECRET:      " + s["file"] + ":" + str(s["line"]) + " -> " + s["preview"])
        for i in r["issues"]:
            print("   ISSUE:       " + i)
        for u in r["externals"]:
            print("   EXTERNAL:    " + u["file"] + ":" + str(u["line"]) + " -> " + u["preview"])
        if r["files"] > 0:
            print("   Files:       " + str(r["files"]))
        if r["risk"] == "red":
            rc += 1
        elif r["risk"] == "yellow":
            yc += 1
        else:
            gc += 1
        rs = r.get("ref_stats", {})
        if rs.get("cross", 0) > 0 or rs.get("broken", 0) > 0:
            print("   Refs: " + str(rs.get("local", 0)) + " local, " + str(rs.get("cross", 0)) + " cross-project, " + str(rs.get("broken", 0)) + " broken")
        if rs.get("generated_skipped", 0) > 0:
            print("   (skipped " + str(rs["generated_skipped"]) + " generated-file patterns)")
        print()
    print("-" * 70)
    avg_score = sum(r.get("standalone_score", 100) for r in results) / max(len(results), 1)
    print("Summary: [!] " + str(rc) + " risky  [-] " + str(yc) + " review  [+] " + str(gc) + " ok")
    print("Avg standalone compatibility: " + str(int(avg_score)) + "/100")
    print("=" * 70)

if __name__ == "__main__":
    td = PROJECTS_DIR
    if "-p" in sys.argv:
        i = sys.argv.index("-p")
        if i + 1 < len(sys.argv):
            td = os.path.abspath(sys.argv[i+1])
    if not os.path.isdir(td):
        print("ERROR: directory not found (" + td + ")")
        sys.exit(1)
    results = [check_project(os.path.join(td, item), item) for item in sorted(os.listdir(td)) if os.path.isdir(os.path.join(td, item))]
    if "--json" in sys.argv:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print_report(results)
