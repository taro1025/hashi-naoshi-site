# はしなおし 公開ページ

iPhone アプリ「はしなおし」（`~/hashi-naoshi`）のトップ・サポート・プライバシーポリシー・利用規約（ja と en）。
GitHub Pages（https://taro1025.github.io/hashi-naoshi-site/ ）で配信する。

- 文言とページの組み立ては `tools/build.py` に全部ある。直したら `python3 tools/build.py` で HTML・ファビコン・sitemap を書き直してコミットする。
- アイコンはアプリの `AppIcon.appiconset/icon.png` から作る。
- App Store の URL は `build.py` の `STORE`。トップ（ja・en）の入手ボタンと `MobileApplication` の `downloadUrl` に使う。
