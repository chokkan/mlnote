# 機械学習帳

機械学習帳は、**機械学習**を学ぶためのノート（**帳**）を、デジタル（**機械**）による新しいカタチの**学習帳**として実現することを目指しています。

この作品は<a rel="license" href="http://creativecommons.org/licenses/by-nc-nd/4.0/">クリエイティブ・コモンズ 表示 - 非営利 - 改変禁止 4.0 国際 ライセンス</a>の下に提供されています。ただし、作品中のコードセル部分は<a rel="license" href="https://opensource.org/licenses/MIT">MITライセンス</a>の下に提供されています。

## ビルド方法

機械学習帳は[Jupyter Book](https://jupyterbook.org/) 2（[MyST](https://mystmd.org/)）でビルドしています。設定は`myst.yml`にあります。ノートブックはビルド時に実行されず、保存されている出力がそのまま表示されます。

```bash
pip install "jupyter-book>=2" ghp-import
python tools/build.py   # _build/html にHTMLを出力
python tools/upload.py  # gh-pagesブランチにコミットしてGitHub Pagesに公開
```

どちらのスクリプトもWindows・macOS・Linuxで同じように動きます。`python tools/upload.py --no-push`とすると、pushせずにローカルの`gh-pages`ブランチだけを更新します。

執筆中のプレビューには`jupyter-book start`が便利です。
