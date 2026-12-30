# 半導体量子コンピュータ完全解説本 付属コード

コミックマーケット109 頒布「半導体量子コンピュータ完全解説本」（しりこんなの）の付属コードです。
本文に登場する計算例と、本書のために作成した図の生成スクリプトを収録しています。

本書の本文・論文から引用した図は、このリポジトリには含まれていません。

## 準備

Python 3.10 以降を想定しています。

```bash
git clone https://github.com/0divisor-crypto/semiconductor-qc-book-code.git
cd semiconductor-qc-book-code
python -m venv .venv && source .venv/bin/activate   # 任意
pip install -r requirements.txt
```

## 本文の計算例（`code/`）

本文のコマンドは、リポジトリの一番上のフォルダで実行します。

| ファイル | 対応する章 | 内容 |
|---|---|---|
| `code/quantum_algorithms_numpy.py` | 第5章 量子回路とアルゴリズム入門 | Deutsch の $U_f$ と Grover 探索の振幅を NumPy で計算 |
| `code/qarray_3qd_reference.py` | 第7章 電荷安定図を計算する | 3ドット＋リザーバの定数相互作用（CI）モデルと QArray のデモ |

```bash
python code/quantum_algorithms_numpy.py
python code/qarray_3qd_reference.py --reference-only   # NumPy だけで動く参照計算
python code/qarray_3qd_reference.py                    # QArray も使う（pip install qarray が必要）
```

計算例のグラフは `figs/new/` に保存されます。

## 演習用Notebook（`code/exercises/`）

第18章の演習 18.1〜18.18 を、問題ごとに実行できるインタラクティブNotebookです。

```bash
jupyter lab code/exercises/chapter18_interactive.ipynb
```

`ipympl` を使ってスライダー付きのグラフを表示します。Notebook実行環境（JupyterLabなど）は別途用意してください。グラフの表示環境によっては `widget` の設定に失敗するため、Notebook内のフォールバックにより `inline` 表示に切り替わります。

Google Colaboratoryでも実行できます。リポジトリをColab環境にアップロードまたはマウントし、`code/exercises/chapter18_interactive.ipynb` を開いてください。Colabでは `ipympl` とスライダー表示を有効にするため、必要に応じて次を最初のセルとして実行します。

```python
!pip install ipympl
%matplotlib widget
```

## 図の生成スクリプト（`figures/`）

キャプションに「本書作成」とある図のうち、ファイル名が `c109_` で始まる18点を作り直せます。

```bash
python figures/make_all.py
```

`figures/out/` に PDF（文字はアウトライン化）、`figures/out/png/` に PNG（400 dpi）が出力されます。

| スクリプト | 生成される図（`c109_〇〇`） |
|---|---|
| `f01.py` | roadmap（本書のロードマップ） |
| `f02.py` | growth（計算量の増え方）、euler（複素平面と干渉）、well（無限量子井戸） |
| `f03.py` | bloch（ブロッホ球）、energy_scales（エネルギースケール） |
| `f04.py` | deutsch（回路図）、t1t2（緩和時間）、honeycomb（2ドットの電荷安定図） |
| `f05.py` | fridge（希釈冷凍機の温度段） |
| `f06.py` | rtn（テレグラフノイズと 1/f）、feedback（フィードバック）、rabi（ラビ振動） |
| `f07.py` | exchange（交換相互作用）、elzerman（読み出し信号）、lz（Landau–Zener）、syndrome（シンドローム測定）、threshold（しきい値） |

- 共通の色・フォント・保存処理は `figures/style.py` にあります。
- 日本語フォントに Noto Sans CJK JP を使います。自動で見つからない場合は、環境変数 `C109_FONT` にフォントファイルのパスを指定してください。
- 乱数を使う図（rtn、elzerman）は種を固定しているので、何度実行しても同じ図になります。
- エネルギースケールや冷凍機の図の数値は典型的な目安です。

## ライセンス

MIT License（`LICENSE` を参照）。

## 誤りの報告

コードや図の誤りを見つけた場合は、Issue でお知らせください。
