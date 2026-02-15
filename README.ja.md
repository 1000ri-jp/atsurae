# atsurae

> AIが、あつらえる — AI動画編集MCPサーバー

Claude、GPT、その他のAIエージェントから、自然言語で動画を編集できるMCPサーバーです。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![MCP Compatible](https://img.shields.io/badge/MCP-compatible-green.svg)](https://modelcontextprotocol.io)

---

## クイックスタート

```bash
# pipでインストール
pip install atsurae

# uvの場合
uv pip install atsurae
```

### Claude Desktop 設定

Claude Desktopの設定ファイル（`claude_desktop_config.json`）に追加:

```json
{
  "mcpServers": {
    "atsurae": {
      "command": "python",
      "args": ["-m", "atsurae"],
      "env": {
        "ATSURAE_API_URL": "https://api.atsurae.ai",
        "ATSURAE_API_KEY": "your-api-key"
      }
    }
  }
}
```

Claude Desktopを再起動すれば、会話で動画編集ができます。

---

## 機能 — 10個のMCPツール

| ツール | 説明 |
|--------|------|
| `atsurae_inspect` | プロジェクト状態を3段階で表示: **L1** 概要、**L2** 構造、**L3** 全詳細 |
| `atsurae_edit` | クリップの追加・移動・トリム・変形・削除 |
| `atsurae_audio` | 音声トラック管理 — 音量、ダッキング、BGM、ナレーション |
| `atsurae_semantic` | 高レベル操作: `close_all_gaps`、`snap_to_previous`、`reorder_clips` |
| `atsurae_batch` | 最大20操作をアトミックに一括実行 |
| `atsurae_preview` | プレビューフレーム取得、イベントポイント、差分表示 |
| `atsurae_analyze` | 品質分析 — ギャップ検出、ペーシング、構成チェック |
| `atsurae_render` | レンダリングの開始・監視・ダウンロード |
| `atsurae_history` | 操作履歴の表示とロールバック |
| `atsurae_pipeline` | エンドツーエンドAI動画制作パイプライン |

---

## 使用例

```
あなた: アップロードしたアバターとBGMで30秒のイントロ動画を作って

Claude: イントロ動画を作成します。まず利用可能なアセットを確認します...

  [atsurae_inspect] → 検出: avatar.mp4, bgm.mp3, logo.png
  [atsurae_edit]    → アバターをレイヤー3、ロゴをレイヤー5に配置
  [atsurae_audio]   → BGMを追加（ナレーション部分は-6dBダッキング）
  [atsurae_semantic] → 全ギャップを閉じ、クリップをスナップ
  [atsurae_analyze] → 品質チェック合格（ギャップなし、ペーシング良好）
  [atsurae_render]  → 1080pでレンダリング中...

Claude: イントロ動画が完成しました！
        長さ: 30秒 | 解像度: 1920x1080 | サイズ: 12.4 MB
        ダウンロード: https://api.atsurae.ai/renders/abc123/output.mp4
```

---

## アーキテクチャ

```
                    MCPプロトコル                REST API
[ユーザー/AIエージェント] ──────────→ [atsurae MCP] ──────────→ [atsurae.ai API]
                                      サーバー                       │
                                                                    ▼
                                                             [動画エンジン]
                                                                    │
                                                                    ▼
                                                             [FFmpegレンダー]
                                                                    │
                                                                    ▼
                                                              [出力 MP4]
```

**レイヤー合成モデル:**

```
L5: テロップ・テキスト
L4: エフェクト（パーティクル、トランジション）
L3: アバター（クロマキー合成済み）
L2: 操作画面・スライド
L1: 背景（3D空間、グラデーション）
```

出力仕様: 1920x1080, 30fps, H.264 + AAC, MP4

---

## API

atsurae.aiはREST APIも提供しており、MCPなしで直接AIエージェントから利用できます。

ドキュメント: [https://docs.atsurae.ai](https://docs.atsurae.ai) *(準備中)*

---

## 開発

```bash
# クローン
git clone https://github.com/1000ri-jp/atsurae.git
cd atsurae

# 開発用インストール
uv pip install -e ".[dev]"

# MCPサーバーをローカル実行
python -m atsurae
```

---

## コントリビュート

コントリビュートを歓迎します。変更を加える前に、まずIssueを作成してご相談ください。

---

## ライセンス

[MIT](LICENSE)

---

**atsurae** は [1000ri-jp](https://github.com/1000ri-jp) によって開発されています。

*AIが、あつらえる* — AIがあなたのために仕立てます。
