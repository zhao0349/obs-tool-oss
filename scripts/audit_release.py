"""发行产物合规审计脚本：确保构建输出目录或单文件 EXE 不夹带原始测验数据、Python/C++ 源码或调试符号。

审计规则：
1. 禁止包含 `.dat`、`.xls`、`.xlsx` 等测验数据文件；
2. 禁止包含 `.py`、`.pyc`、`.c`、`.cpp`、`.obj`、`.pdb` 等源代码、字节码或调试符号文件；
3. 禁止包含 `.venv*`、`__pycache__`、`validation` 和 `results` 等环境、验证或结果目录；
4. 载荷中的 VC++ 运行库须与构建时所选 Release x64 CRT 的清单及 SHA-256 一致；
5. 若审计目标为单文件 `.exe`，额外校验 Windows PE 头（`MZ`）并计算文件字节数与 SHA-256 摘要。
"""

from fnmatch import fnmatchcase
import hashlib
import json
from pathlib import Path
import sys

release_root = Path(sys.argv[1]).resolve()
if not release_root.exists():
    raise SystemExit("发行目录不存在")

forbidden_entries: list[str] = []
pending_runtime: dict[str, str] = {}
if len(sys.argv) > 3:
    manifest = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    pending_runtime = {
        path.casefold(): digest for path, digest in manifest["files"].items()
    }
runtime_patterns = (
    "msvcp140*.dll",
    "vcruntime140*.dll",
    "concrt140*.dll",
    "vccorlib140*.dll",
)
candidate_files = (
    sorted(p for p in release_root.rglob("*") if p.is_file())
    if release_root.is_dir()
    else [release_root]
)

for file_path in candidate_files:
    relative_path = (
        file_path.relative_to(release_root)
        if release_root.is_dir()
        else Path(file_path.name)
    )
    # Windows 保留文件名的大小写，覆盖同名 DLL 后目录项仍可能沿用旧拼写。
    runtime_hash = pending_runtime.pop(relative_path.as_posix().casefold(), None)
    if runtime_hash is not None:
        invalid_runtime = hashlib.sha256(file_path.read_bytes()).hexdigest() != runtime_hash
    else:
        invalid_runtime = any(
            fnmatchcase(file_path.name.casefold(), pattern)
            for pattern in runtime_patterns
        )
    if file_path.is_file() and (
        file_path.suffix.lower()
        in (
            ".dat",
            ".xls",
            ".xlsx",
            ".pdb",
            ".py",
            ".pyc",
            ".c",
            ".cpp",
            ".obj",
        )
        or any(
            part.casefold().startswith(".venv")
            or part.casefold() in ("__pycache__", "validation", "results")
            for part in relative_path.parts
        )
        or invalid_runtime
    ):
        forbidden_entries.append(str(relative_path))

missing_runtime = sorted(pending_runtime)
audit_report = dict(
    directory=str(release_root),
    files=len(candidate_files),
    forbidden=forbidden_entries,
    missing_runtime=missing_runtime,
    passed=not forbidden_entries and not missing_runtime,
)

if release_root.is_file():
    raw_bytes = release_root.read_bytes()
    audit_report.update(
        bytes=release_root.stat().st_size,
        sha256=hashlib.sha256(raw_bytes).hexdigest(),
        pe_header=raw_bytes[:2] == b"MZ",
    )
    audit_report["passed"] = (
        audit_report["passed"] and audit_report["pe_header"]
    )

report_output_path = (
    Path(sys.argv[2])
    if len(sys.argv) > 2
    else Path("validation/release-audit.json")
)
report_output_path.write_text(
    json.dumps(audit_report, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(audit_report)
raise SystemExit(0 if audit_report["passed"] else 1)
