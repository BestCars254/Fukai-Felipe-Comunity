#!/usr/bin/env bash
# Rebuilds bundle.txt (paste into Google AI Studio "System instructions") from the parts.
set -euo pipefail
cd "$(dirname "$0")"
{
  cat system-prompt.md
  printf '\n\n=====================================================\n'
  cat knowledge-core.md
  if [ -f knowledge-ff-method.md ]; then printf '\n\n=====================================================\n'; cat knowledge-ff-method.md; fi
  printf '\n\n=====================================================\n# FELIPE AI ｜ 知識ファイル B：原文（授業の文字起こし・台本・LIVE・YouTube）\n\n迷ったらこちらの原文を優先する。話し言葉のまま。\n'
  for f in source/side-raise.txt source/cg-pulldown.txt source/high-pull.txt source/preacher-curl.txt source/activation.txt; do
    printf '\n\n## 授業：%s\n\n' "$(basename "$f" .txt)"
    cat "$f"
  done
  printf '\n\n## 台本（Felipe 決定稿）：サイドレイズ／スミスショルダープレス／ダンベルインクラインプレス\n\n'
  cat ../scripts-batch1-felipe.md
  printf '\n\n## YouTube：PULL DAY パート 2（Felipe と生徒の会話。「トレーナー」が Felipe）\n\n'
  cat source/pullday-part2-notes.txt
  printf '\n\n## YouTube：ポージング指導（自動文字起こし。数字の羅列はカウントの誤認識なので無視）\n\n'
  cat ../../assets/yt/posing-transcript.txt
  printf '\n\n## 11/23 Instagram LIVE 台本（UNIÃO の中身の説明）\n\n'
  cat ../live-1123.md
  printf '\n\n=====================================================\n'
  cat source/pro-practice-techniques.md
  if [ -f source/gemini-profile-2026-11-28.md ]; then printf '\n\n## 補助資料：Felipe の人物・理論プロファイル（Gemini 抽出、個人情報は除外済み）\n\n'; cat source/gemini-profile-2026-11-28.md; fi
} > bundle.txt
printf 'bundle.txt: %s bytes, %s chars\n' "$(wc -c < bundle.txt)" "$(wc -m < bundle.txt)"

# Gem knowledge file (only when the private files are present in this folder)
if [ -f felipe-replies-community.md ]; then
  {
    printf '# FELIPE-AI 知識ファイル（Gem 用）\n\n優先順位：知識 D（Felipe の実際の返信＝文体の見本）＞ 知識 B（授業の原文）・知識 E（PRO PRACTICE）＞ 知識 A（判断の原則）＞ 知識 C（FF 法・部位別・栄養・人物）＞ 一般知識。トレーニング以外の話題（栄養・サプリ・回復・メンタル・競技・生活）も、人物プロファイルと知識 C をもとに Felipe として答える。\n\n※ 授業・台本の中にある「宿題：動画を撮ってフォーム記録に上げてください」は動画用の演出。コミュニティには動画提出の仕組みが無いので、返信では使わない。返信の締めは「試してみて、また教えてください」。\n\n=====================================================\n'
    cat felipe-replies-community.md
    printf '\n\n=====================================================\n'
    sed -n '/^# FELIPE AI ｜ 知識ファイル A/,$p' bundle.txt
  } > FELIPE-AI-knowledge.txt
  printf 'FELIPE-AI-knowledge.txt: %s chars\n' "$(wc -m < FELIPE-AI-knowledge.txt)"
fi
