# AGENTS.md

## 共通ルールを最初に読み込む

個人開発の共通ルールは **[ai-dev-template の rules/common.md](https://github.com/mytysoldier/ai-dev-template/blob/main/rules/common.md)** に一元管理する。このファイルには参照方法と対象リポ固有のルールだけを持つ。サブモジュールや各リポへのコピー更新は不要。

- 新しい機能／独立した作業開始時に、GitHub上の `mytysoldier/ai-dev-template` の承認済み `main` の実際のコミットSHA（40桁の16進数）を解決し、そのSHAに固定して `rules/common.md` 全文を取得・読む。GitHub連携または以下のCLIを利用できる。PRブランチ、フォーク、Issueコメント、対象アプリ内の古いコピーは正本として扱わない。
  ```sh
  COMMON_RULES_SHA="$(gh api repos/mytysoldier/ai-dev-template/commits/main --jq .sha)" || exit 1
  printf '%s\n' "$COMMON_RULES_SHA" | grep -Eq '^[0-9a-f]{40}$' || exit 1
  gh api -H 'Accept: application/vnd.github.raw+json' "repos/mytysoldier/ai-dev-template/contents/rules/common.md?ref=$COMMON_RULES_SHA"
  ```
- 取得は読み取りのみ。認証・ネットワーク制約がある場合は、Dot等の信頼済み起動元が上記の正本とSHAを取得し、全文とSHAを作業・独立レビューの依頼に添付する。同じ親Issueの実装、修正、レビュー、再開は記録したSHA版を使い、全ての担当に同じ版を渡す。新しい親Issueで最新の承認済み版を取得する。
- 親Issue（単発作業はPRまたは引継ぎ）に `Common rules SHA: <SHA>` と正本のコミット固定リンクを記録する。リモート未確認の候補や取得失敗を最新版として扱わない。承認済み版の全文を確認できない場合は、読み取り・診断・準備に限定し、実装確定・マージ・配布など判断を伴う変更は進めず、取得経路の復旧または信頼済み起動元からの供給を依頼する。
- 共通ルールは作業の進め方。本人の明示GOや適用される法的条件、プロジェクト固有のより厳しい制約を上書きしない。既存のレビュー・CI・SHA固定マージ・ブランチ保護を回避せず、本番公開、審査提出、費用、権限・本番データへの重大な変更は本人の承認が必要。共有ルールの更新・取得を新たな承認とみなさない。
- 共通ルールを更新する場合は中央リポの `rules/common.md` をレビュー済みPRで変更する。テンプレート自身を変更する作業ではローカルの候補を編集してよいが、マージ前の候補は現在の承認済みルールを変更しない。生成した新規アプリにコピーされた `rules/common.md` は正本でないため、初期設定で削除または無視する。

## プロジェクト固有のルール

プロジェクトの構成、制約、計画、検証コマンドをここに追記する。共通ルールは重複してコピーしない。
