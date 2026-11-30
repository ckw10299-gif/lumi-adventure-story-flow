# 环境准备与授权

## LibTV

已安装时直接检查连接。首次在 Windows PowerShell 安装：

```powershell
codex plugin marketplace add https://github.com/liblib-ai/marketplace.git --ref main
codex plugin add libtv@libtv
```

新建 Codex 对话，在 MCP 连接管理找到 LibTV，点击连接或登录。用自己的 LibTV 账号在浏览器授权，再回 Codex。授权页过期时从连接管理重新发起，使用新链接。该插件服务地址为 https://mcp.liblib.tv/mcp，OAuth 由客户端处理。

输入：「检查 LibTV 的 doctor，确认当前身份、团队、工具执行准入及目标项目访问权限。仅检查，不上传素材、不生成视频。」若授权成功但不能生成，分别查团队/项目权限与执行准入。官方说明：https://github.com/liblib-ai/marketplace

## VoxCPM2

先复用已部署服务：打开 http://127.0.0.1:8808，生成短句并试听。页面没开而本地已有 VoxCPM 源码、模型和虚拟环境时，从已有目录启动。缺少环境才执行首次安装。以下为 Windows 示例，需要 Git、Python 3.11、模型下载空间，另准备可用的 ffmpeg 和 ffprobe。

```powershell
git clone https://github.com/OpenBMB/VoxCPM.git
Set-Location VoxCPM
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe app.py --port 8808 --device auto
```

根据官方说明配置与设备匹配的 PyTorch。GPU 环境可检查 torch.cuda.is_available()；无兼容 GPU 时可用 --device cpu，耗时通常更长。首次运行可能下载模型。如不能下载，按官方说明从 ModelScope 获取权重，再通过当前 app.py --help 所列的本地模型参数指定下载目录。端口占用时优先判断是否已有服务可复用。权重存放位置、端口和参考音色按本机调整。

试音文案：「从星星镇出发，今天见到第一只噜咪。」检查短句能合成、试听和保存 WAV。项目配音时将当前全文粘贴到文案字段，音色描述放控制字段，参考音频使用有权使用的录音。官方说明：https://github.com/OpenBMB/VoxCPM
