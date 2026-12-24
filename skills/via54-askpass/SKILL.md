---
name: via54-askpass
description: Mandatory sole credential/secret/password/API-key/TOTP/sudo/confirmation prompt tool across all via54Lab agents and terminals. Never ask for secrets in chat or spawn any other dialog.
---

<!-- via54-askpass-rule:start -->
## 强制凭据输入规范：`via54askpass`（唯一合法通道）

任何时候需要密码、API Key、Token、私钥口令、TOTP 动态码、`sudo` 密码或高危操作确认，**必须且只能**调用 `via54askpass`：

- **Windows**：`via54askpass.exe`（位于 `D:\agent\ai\projects\via54OS\bin\via54askpass.exe`，别名 `askpass.exe` / `v54-ask.exe` / `ssh-askpass.exe` / `git-askpass.exe`；Git Bash 可直接调用 `via54askpass`）
- **Linux / macOS**：`via54askpass`（位于 `~/.local/bin/via54askpass`，并已设置 `SSH_ASKPASS` / `GIT_ASKPASS` / `SUDO_ASKPASS`）

### 严禁行为
1. **严禁**让用户在聊天窗口中直接输入任何密码、API Key、Token、私钥口令或验证码。
2. **严禁**自建或调用任何其他弹窗/交互提示（禁止 WinForms、Tkinter、InputBox、HTML 弹窗、`Read-Host -AsSecureString`、`getpass`、`zenity`、`osascript`、Microsoft Git Credential Manager 弹窗等）。
3. **严禁**回显、打印、总结、写入日志、写入磁盘或提交 `via54askpass` 返回的值；仅能通过内存变量、stdin 或临时进程环境变量传给目标程序。

### 标准调用方式
```bash
via54askpass secret --title "<服务名>" --prompt "<输入说明>" --note "<用途>" --lang zh
via54askpass totp --title "<服务名>" --lang zh
via54askpass confirm --title "<操作>" --prompt "<确认内容>" --command "<完整命令>" --lang zh
via54askpass pass                         # 复用已解封主密码会话，无会话时弹窗
via54askpass vault --vault-key <键名>     # 弹窗取密并直接加密入库 v54-vault
```

- **stdout** 仅输出单行原始 UTF-8 值（加 `-n` / `--no-newline` 可去除换行），所有提示与错误走 **stderr**。
- **退出码**：`0` 成功 · `1` 用户取消 · `2` 参数错误 · `3` 无桌面/不可用 · `4` 超时 · `5` 校验失败。
<!-- via54-askpass-rule:end -->
