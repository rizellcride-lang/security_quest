# Security Quest
日本語の個人向けセキュリティ学習サイト。スマホで予習・復習し、PCの許可された演習環境で実操作するための教材です。

## 推奨順序
1. 基礎ストーリー研修（2事件・各10問）→ 事件報告
2. 基礎300問で苦手なコマンドを復習
3. 攻防研究室・実践ラボ → SOC → 証拠解析・復旧
4. Linux実操作・検知開発 → 総合職業体験

研修では答えを参照可。ストーリーは自力正解と参照ありを区別し、1・3・7・14・30日の間隔で復習します。学習記録はブラウザ内に保存され、端末間で自動同期しません。

## 開発
- data/basic_questions.json: 従来の300問。IDは学習履歴との対応に必要なので変更しない。
- data/story_cases.json: 事件・工程・選択肢・正解番号（0始まり）・解説・次の工程・模範報告。
- app.js / story.js: 表示・回答・保存処理。
- sw.js: オフラインキャッシュ。教材・ファイル追加時にはキャッシュ一覧とバージョンを更新する。

Python 3 があるPCでリポジトリのルートから実行：
```sh
python -m unittest discover -s tests -v
python -m http.server 8000
```
ブラウザで http://localhost:8000/ を開く。JSON取得のため、HTMLを直接ファイルとして開かずHTTPで配信する。

## 教材品質と安全
教材はAIを利用して作成。架空ログ・模擬操作中心で実際の外部ネットワークを攻撃しない。実習は自分の隔離環境または明示的に許可されたサービスのみ。技術監査・全ブラウザ動作試験は未完了。記述式報告は自動で内容を採点しない。

参考資料（全問照合済みという意味ではない）：
- RFC 9110 https://www.rfc-editor.org/rfc/rfc9110.html （HTTP）
- GNU Coreutils https://www.gnu.org/software/coreutils/manual/ （基本操作）
- NIST SP 800-61 Rev.3 https://csrc.nist.gov/pubs/sp/800/61/r3/final （事故対応）
- OverTheWire Bandit https://overthewire.org/wargames/bandit/ （Linux実習）
- TryHackMe https://tryhackme.com/ （許可済み実習）

更新日：2026-12-02
