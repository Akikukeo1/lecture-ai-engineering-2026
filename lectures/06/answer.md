# 第6回 解答

## 演習

- STEP 1 のツールの名前：`glossary_search_glossary`（従来のエージェントは `search_materials`）
- STEP 2 の [tool call]：`[tool call]   glossary_search_glossary({'query': '3レベル'})`
- STEP 3 の [tool call]：
  - `[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`
  - `[tool call]   glossary_search_glossary({'query': 'MCP'})`
- STEP 4 の [tool call]：`[tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 Versioning overview', 'topics': ['general']})`
- 気づき・疑問：設定ファイルへの追加だけで3つのMCPサーバーに接続でき、7個のツールがモデルから利用可能になった。STEP 3ではfetchだけでなく用語集も呼び出されており、異なるサーバーの情報を組み合わせられることが分かった。一方で、ツールの定義や取得した情報はコンテキストを消費する。必要なツールだけを公開する構成と比較すれば、精度や費用への影響を評価できそうだ。

### 実行結果

モデル：`gemini-3.5-flash-lite`

| STEP | 入力トークン | 出力トークン | モデル応答回数 |
| --- | ---: | ---: | ---: |
| 2 | 5,377 | 150 | 2 |
| 3 | 10,289 | 141 | 3 |
| 4 | 6,353 | 96 | 2 |

`uv run pytest -q`：47 passed, 1 skipped, 1 warning in 3.45s。警告はPython 3.17で削除予定の型に関する依存ライブラリの非推奨警告で、テスト失敗はなかった。

各質問の内容やツールの戻り値が異なるため、トークン数の差をツール数だけの影響とは断定できない。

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
