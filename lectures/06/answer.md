# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：`glossary_search_glossary`（従来のエージェントは `search_materials`）
- STEP 2 の [tool call]：`[tool call]   glossary_search_glossary({'query': '3レベル'})`
- STEP 3 の [tool call]：`[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`、`[tool call]   glossary_search_glossary({'query': 'MCP'})`
- STEP 4 の [tool call]：`[tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 Versioning overview', 'topics': ['general']})`
- 気づき・疑問：設定ファイルへの追加だけで3つのMCPサーバーに接続でき、7個のツールが利用可能になった。STEP 3ではfetchと用語集の両方が呼び出され、異なるサーバーの情報を組み合わせられることが分かった。入力トークン数はSTEP 2〜4でそれぞれ5,377、10,289、6,353だったが、質問や戻り値が異なるため、差の原因は特定できない。必要なツールだけを公開する構成と比較してみたい。テストは47件成功、1件スキップ、非推奨警告1件だった。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：発展
- やったこと：Codex CLIの公式ドキュメントを参照し、演習の `app/mcp_servers.json` と比較した。調査日：2026年11月30日。参照先：https://developers.openai.com/codex/mcp 、https://developers.openai.com/codex/config-reference
- 結果：演習はJSONの `mcpServers`、CodexはTOMLの `[mcp_servers.<名前>]` に接続先を記述する。ローカルサーバーはどちらも `command` と `args`、リモートサーバーは `url` で指定する。演習ではアプリ内の固定パスから設定を読むが、Codexではユーザー共通の `~/.codex/config.toml` と信頼済みプロジェクトの `.codex/config.toml` を使い分けられる。Codexにはツールの許可・除外リストや承認設定、OAuthログインもある。
- 気づき・疑問：MCPの通信方式は共通でも、設定形式や公開するツール、権限管理はホストの実装によって異なる。モデルの判断だけに頼らず、用途に応じて利用可能な操作をホストやサーバー側で制限することが重要だと考えた。Codexへの実接続は未検証。
