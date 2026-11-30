# 第6回 解答

## 演習

<!-- 実行後に、表示された行をそのまま貼り付ける。 -->

- STEP 1 のツールの名前：
- STEP 2 の [tool call]：
- STEP 3 の [tool call]：
- STEP 4 の [tool call]：
- 気づき・疑問：

## 宿題

- 取り組んだレベル：発展
- やったこと：Codex CLIの公式ドキュメントを参照し、演習で使う `app/mcp_servers.json` の設定と比較した。調査日は2026年11月30日。
- 結果：演習ではJSONの `mcpServers` に接続先を記述するが、CodexではTOMLの `[mcp_servers.<名前>]` に記述する。ローカルサーバーはどちらも `command` と `args`、リモートサーバーは `url` で指定する。Codexではユーザー共通の `~/.codex/config.toml` と、信頼済みプロジェクトに適用する `.codex/config.toml` を使い分けられる。演習ではアプリ内の固定パスから設定を読む。Codexにはさらにツールの許可・除外リストや承認設定、OAuthログインなどがある。
- 気づき・疑問：MCPの通信方式は共通でも、設定ファイルの形式やツールの公開範囲、権限管理はホストの実装に依存する。ツールを選ぶモデルの判断だけに頼らず、用途に応じて利用可能な操作をホストやサーバー側で制限する設計が重要だと考えた。実際のCodexへの接続は未検証。

### 設定の対応例

```toml
[mcp_servers.glossary]
command = "uv"
args = ["run", "python", "-m", "app.mcp_server"]

[mcp_servers.aws]
url = "https://knowledge-mcp.global.api.aws"
```

ローカルサーバーの例はリポジトリのルートを作業ディレクトリとする想定。

### 参照先

- https://developers.openai.com/codex/mcp
- https://developers.openai.com/codex/config-reference
