# 第三方组件与分发说明

自有代码、脚本、测试和文档：作者 [zhao0349](https://github.com/zhao0349)，GPL-3.0-or-later，正文见根目录 [LICENSE](../LICENSE)。自有图标单独采用 CC BY-NC-SA 4.0，范围见 [ASSET_LICENSE.md](../ASSET_LICENSE.md)。第三方组件及保存的上游资料保留原始版权和许可，不由本项目重新授权。

## 运行时与构建工具

依赖版本固定在 [requirements.lock](../requirements.lock)。安装某个 wheel 不等于其全部模块都进入最终 EXE；发行时以载荷审计和实际构建为准。

| 组件 | 版本/角色 | 许可与来源 |
|---|---|---|
| CPython | Python 3.11–3.12；云端构建固定 3.12.10 | PSF 及其所含第三方许可；[Python 许可](https://docs.python.org/3/license.html)。发行时记录实际版本。 |
| PySide6 / shiboken6 | 6.8.3，运行时 | wheel 元数据声明 LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only；具体文件/模块和内含第三方代码按实际许可。[官方许可](https://doc.qt.io/qtforpython-6.8/licenses.html)、[6.8.3 源码](https://download.qt.io/official_releases/QtForPython/pyside6/PySide6-6.8.3-src/)。 |
| Qt | 6.8.3，随 PySide6 提供 | 不同模块可能适用 LGPLv3、GPLv3 或第三方许可，不能笼统将所有模块称为 LGPL。[Qt 6.8 许可](https://doc.qt.io/qt-6.8/licensing.html)、[源码](https://download.qt.io/archive/qt/6.8/6.8.3/submodules/)。 |
| OpenSSL / libffi | 官方 Windows CPython 3.12.10 对应 OpenSSL 3.0.16、libffi 3.4.4 | Apache-2.0 / MIT。构建时实际检测的 OpenSSL 版本随发行包记录于 `docs/licenses/SOURCES.txt`。[CPython 3.12.10 的上游依赖清单](https://github.com/python/cpython/blob/v3.12.10/PCbuild/get_externals.bat) |
| Nuitka | 4.3，编译工具及部分运行时 | AGPLv3；适用文件附 Nuitka Runtime Library Exception，允许符合例外的编译输出采用自有程序许可。[固定版本例外正文](https://github.com/Nuitka/Nuitka/blob/4.3/LICENSE-RUNTIME.txt)。例外不改变编译器自身或第三方组件的许可。 |
| zstandard | 0.25.0，构建/压缩支撑 | Python 绑定 BSD-3-Clause；底层 zstd 及实际编入部分按各自许可。 |
| ordered-set | 4.1.0，构建工具依赖 | MIT；[上游](https://github.com/rspeer/ordered-set)。 |
| ziglang | 0.16.0，构建编译器 | Zig 主体 MIT；工具链所含 LLVM、C 库等有各自许可，不能概括为全部 MIT。[上游](https://github.com/ziglang/zig)。 |
| setuptools | 84.1.0，构建后端 | MIT；[上游](https://github.com/pypa/setuptools)。 |
| Microsoft Visual C++ v14 x64 运行库 | 0.6.1 单文件程序随附 Visual Studio 官方 REDIST 的 x64 Release CRT 文件 | 版权所有 Microsoft Corporation。DLL 保持微软发布时的内容，适用微软软件许可条款。用户无需预装运行库。[微软运行库说明及获取入口](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist/) |

## 保留的许可资料

`docs/licenses/` 保存上游原始正文、版权和来源，Qt 子目录保留上游路径；其中包含某项声明不代表该组件一定进入程序。不要为了精简文档删除许可正文或将第三方资料统一改成 GPL。`SOURCES.txt` 中的校验值用于辨认既有上游归档，不代替发行物对应源码核验。

`verify_preview.py` 会把根目录 LICENSE、ASSET_LICENSE.md、本说明、`docs/licenses/` 和构建环境的 Python 许可整理到通知 ZIP。此步骤只整理许可资料，不证明已提供全部对应源码，也不证明图标与代码组合分发已符合全部条件。

### 微软运行库的再分发

微软将 Visual Studio 的可再分发文件列为 Distributable Code。再次分发本程序时，应将适用清单内的 CRT 文件以原样随应用交付，保留文件内的版权、商标及其他权属标识。再分发者须遵守其适用的条款，包括要求其分发商及外部最终用户同意对微软组件提供至少同等保护的条件。不得暗示微软为应用背书，不得将微软代码用于恶意、欺骗或违法的程序。以上条件适用于包内的微软组件。应用自有代码与素材各自的许可见本文开头。[Visual Studio 软件许可条款](https://visualstudio.microsoft.com/license-terms/) · [2022 版可再分发文件清单](https://learn.microsoft.com/en-us/visualstudio/releases/2022/redistribution) · [2026 版可再分发文件清单](https://learn.microsoft.com/en-us/visualstudio/releases/2026/redistribution)

## 0.6.1 的对应源码与重建

Windows x64 单文件程序的应用源码、素材、依赖锁和构建脚本均可从 [v0.6.1 标签](https://github.com/zhao0349/obs-tool-oss/tree/v0.6.1)取得，也可直接下载[本版源码 ZIP](https://github.com/zhao0349/obs-tool-oss/archive/refs/tags/v0.6.1.zip)。Qt、PySide6、shiboken6 等上游源码下载地址及 Qt 归档校验值见 [SOURCES.txt](licenses/SOURCES.txt)。发行页提供通知 ZIP 和本版的 SHA-256 校验清单。

Qt、PySide6 和 shiboken6 中采用 LGPLv3 的组件，可由使用者修改、替换、重新组合运行，也可为调试修改后的组件进行逆向工程。单文件程序启动时将库解包到临时目录。要持续使用自己的库，可在源码构建环境中替换库，再生成包含改动的新 EXE。该路径使用 GPL 许可下的完整应用源码和构建脚本，详见 [LGPLv3 第 4 节](licenses/LGPL-3.0.txt)。

1. 在 Windows x64 上准备 Python 3.12.10 和 PowerShell 7。从本版源码根目录运行以下命令：

   ```powershell
   py -3.12 -m venv .venv-obs-release
   $python = '.\.venv-obs-release\Scripts\python.exe'
   & $python -m pip install -r requirements.lock
   ```

2. 按 [Qt for Python 源码构建指南](https://doc.qt.io/qtforpython-6.8/building_from_source/index.html)准备与 Windows x64、Python 和 Qt 接口兼容的修改版。若修改了绑定或随附的 Qt 库，将自己构建的配套 wheel 放入 `build/qt-wheels/`，该目录只放本次要替换的 wheel，然后运行：

   ```powershell
   $wheels = (Get-ChildItem -LiteralPath build/qt-wheels -Filter '*.whl' -File).FullName
   & $python -m pip install --no-index --no-deps --force-reinstall @wheels
   ```

3. 根据[源码构建说明](https://github.com/zhao0349/obs-tool-oss/blob/v0.6.1/docs/DEVELOPMENT.md)准备官方 x64 Release CRT，再在同一环境中确认 Qt 版本并重新打包。从替换库到重新打包之间保留刚安装的修改版。以下命令用新的输出目录生成随附运行库的 EXE：

   ```powershell
   & $python -c "from PySide6 import QtCore; print(QtCore.qVersion(), QtCore.__file__)"
   pwsh -File scripts/build.ps1 -Mode onefile -OutputDir build/modified-onefile -ReportDir validation/modified-onefile
   ```

   如需逐个替换和调试 DLL，可将上一条构建命令的模式改为 `-Mode standalone`，使用新的输出目录。保持架构和接口兼容，关闭运行中的程序后，在输出目录的 `launch.dist` 中按原有相对路径替换 DLL 或插件，启动该目录中的程序。

应用图标和界面 SVG 的作者为 [zhao0349](https://github.com/zhao0349)，采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)。图标以独立素材提供：要使用自己的图标，可在源码中以相同文件名和格式替换 `assets/branding/app-icon-v1/windows/obs-tool.ico`、`src/obs_tool/assets/branding/*.png` 和 `src/obs_tool/assets/*.svg` 后重新构建。再分发原图标或其改编作品时保留署名、许可、适用的修改说明并遵守素材的非商业及相同方式共享条件；自有程序代码按 GPL-3.0-or-later 使用和再分发。完整素材范围及署名示例见 [图标许可](../ASSET_LICENSE.md)。

## 二进制发行前的要求

1. 记录精确应用提交、Python/OpenSSL、PySide6/Qt、Nuitka 和实际运行库版本；保留构建脚本与依赖锁，公开取得与二进制一致的自有源码和构建所需材料。
2. 选择并落实实际组件的许可路径。若依 GPLv3 分发组合物，按其第 6 节提供相应源码；若保留 LGPL 组件路径，还须核实 onefile 形态下修改库、重新链接/替换及调试修改库所需安排。
3. 核实对应源码是否覆盖必要的库和构建材料、获取位置与版本是否准确。仅提供项目首页、通用上游链接或自动源码 ZIP 不足以自动认定符合要求。依据：[GPLv3 正文](https://www.gnu.org/licenses/gpl-3.0.html)、[Qt 官方义务说明](https://www.qt.io/development/open-source-lgpl-obligations)。
4. 自有图标的非商业许可不能附加到 GPL 代码。保留图标的发行包同时涉及受限素材，不能宣称整体全部 GPL；需要可商用的完整包时替换图标或取得额外授权。最终组合物的可分离性及分发条件须单独核实。

当前待办集中在仓库的 [ROADMAP](https://github.com/zhao0349/obs-tool-oss/blob/main/docs/ROADMAP.md)。本页说明已识别的许可与交付要求，不把源码许可声明等同于最终二进制许可验收。
