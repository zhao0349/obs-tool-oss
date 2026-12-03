"""Nuitka 4.3 封包插件：选择本次 Visual Studio 工具链的 Release x64 CRT。"""

import hashlib
import json
import os
from pathlib import Path
import shutil

from nuitka.freezer.DllDependenciesWin32 import getMSVCRedistPath
from nuitka.plugins.PluginBase import NuitkaPluginBase
from nuitka.Tracing import inclusion_logger


class VcRuntimePlugin(NuitkaPluginBase):
    """在 Nuitka 复制完依赖、压缩 onefile 前，从同一套 REDIST 复制原版 DLL。"""

    plugin_name = "obs-vc-runtime"

    def onStandaloneDistributionFinished(self, dist_dir: str) -> None:
        """用原版替换依赖包的同名副本，并记录每个交付路径对应的源文件摘要。"""
        arch_dir = getMSVCRedistPath(logger=inclusion_logger)
        if not arch_dir or Path(arch_dir).name.casefold() != "x64":
            raise RuntimeError("未找到本次 Windows x64 构建使用的 Visual Studio REDIST")
        crt_dirs = sorted(Path(arch_dir).glob("Microsoft.VC*.CRT"))
        if len(crt_dirs) != 1:
            raise RuntimeError("所选 x64 REDIST 中应有一个 Microsoft.VC*.CRT 目录")
        crt_dir = crt_dirs[0]
        originals = {dll.name.casefold(): dll for dll in crt_dir.glob("*.dll")}
        required = {
            "msvcp140.dll",
            "vcruntime140.dll",
            "vcruntime140_1.dll",
            "concrt140.dll",
        }
        if missing := required.difference(originals):
            raise RuntimeError("所选 Release CRT 缺少 " + ", ".join(sorted(missing)))

        root = Path(dist_dir)
        # 根目录提供整套 CRT，包括同版 DLL 的传递依赖；保留 Qt 等包已采用的子目录布局。
        destinations = {root / dll.name for dll in originals.values()}
        destinations.update(
            dll for dll in root.rglob("*.dll") if dll.name.casefold() in originals
        )
        source_hashes = {
            name: hashlib.sha256(dll.read_bytes()).hexdigest()
            for name, dll in originals.items()
        }
        files = {}
        for destination in sorted(destinations):
            name = destination.name.casefold()
            shutil.copyfile(originals[name], destination)
            files[destination.relative_to(root).as_posix()] = source_hashes[name]
        audit = {
            "source": f"VC/Redist/MSVC/{crt_dir.parent.parent.name}/x64/{crt_dir.name}",
            "files": files,
        }
        Path(os.environ["OBS_VC_RUNTIME_AUDIT"]).write_text(
            json.dumps(audit, indent=2) + "\n", encoding="utf-8"
        )
