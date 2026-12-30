# linkedin-employee

A Claude Code plugin that helps employees write LinkedIn content in their own voice and check it
before publishing. **You approve everything**: Claude only drafts. You publish
with a script that uses LinkedIn's official API, so there is no copying between Claude and LinkedIn. It never logs in or scrapes.

帮助员工用自己的语气写 LinkedIn 内容，并在发布前做合规检查。**一切由你批准**：Claude 只写草稿，
由你本人运行官方 API 脚本发布，不用来回复制粘贴。不登录、不抓取。

| Command | What it does | 用途 |
| --- | --- | --- |
| `/linkedin-employee:setup` | Save your voice and company policy (run first) | 设置语气和公司政策（建议先运行） |
| `/linkedin-employee:maintain` | Weekly check-in, approval queue, publishing | 每周维护、待批准草稿、发布 |
| `/linkedin-employee:post` | Draft or rewrite posts, plan content | 写帖子、改帖子、排内容计划 |
| `/linkedin-employee:profile` | Improve headline, About, experience, skills | 优化个人档案 |
| `/linkedin-employee:engage` | Comments, replies, connection notes, messages | 评论、回复、加好友附言、私信 |
| `/linkedin-employee:check` | Check for confidential details, policy, disclosure, length | 发布前检查 |

## Install / 安装

```bash
claude plugin marketplace add chejungchang26/linkedin-employee
```

```bash
claude plugin install linkedin-employee@linkedin-employee-marketplace
```

Requires Python 3 (standard library only). 需要 Python 3，仅用标准库。

## Publishing / 发布

Set up the [official API script](references/publishing.md) once. For each post, it shows the exact text and
asks you to type `PUBLISH` and enter your token.

先设置一次[官方 API 脚本](references/publishing.md)。每次发布前会显示全文，由你输入 `PUBLISH` 和令牌确认。

LinkedIn does not let ordinary apps read past posts, edit profiles or send messages, so those steps stay
manual. 读取旧帖、修改档案、发私信没有对普通应用开放，仍需手动操作。

## Your data / 数据

Your voice, policy and drafts are saved on your machine in `~/.claude/linkedin-employee/`, outside the plugin.
Claude reads them, along with your drafts, when you use a command.

语气、政策和草稿保存在本机的上述目录，不在插件内；使用命令时，Claude 会读取它们。

A clean check does not replace approval from your legal or communications team.
检查结果不能代替公司法务或公关部门的批准。

This is an independent project, not affiliated with or endorsed by LinkedIn. 本项目与 LinkedIn 无关联。

## Development / 开发

```bash
python3 -m unittest discover tests
claude plugin validate . --strict
```

See the [privacy policy](PRIVACY.md). 参见[隐私政策](PRIVACY.md)。

## License / 许可证

[MIT](LICENSE)
