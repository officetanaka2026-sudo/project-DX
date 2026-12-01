# SETS（試作）

サーファーが波チェック動画を投稿し合う、招待制の波情報アプリの試作版です。
Expo（React Native）で、iPhone・Android の両方に対応しています。

- デザイン：D案（白地 × 黒 × ネオンライム。ライムは8点以上だけ）
- 画面：波情報（点数順／更新順）→ ポイント要約 → 縦スワイプの動画、LIVE（すべて／フォロー中／近く）、投稿（カメラ）、記録（会員番号カード）
- 点数：直近1時間の投稿（サイズ・面・混雑・🤙）から10点満点で自動計算（`src/lib/score.ts`）
- データ：今はサンプル（`src/lib/data.ts`）。自分で撮った動画はアプリを閉じると消えます。サーバー（Supabase）と動画配信は次の段階で接続します。

## iPhone で試す

1. iPhone に「Expo Go」アプリを入れる（App Store、無料）
2. Mac でこのフォルダを開き、`npm install` → `npx expo start`
3. 表示された QR コードを iPhone のカメラで読む

## 開発

```bash
npx tsc --noEmit   # 型チェック
npx expo lint      # lint
npx expo export -p web   # パソコンのブラウザ用に書き出し（確認用）
```
