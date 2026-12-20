<p align="center"><a href="README.zh-CN.md">简体中文</a>　·　<strong>日本語</strong>　·　<a href="README.md">English</a></p>

![Optimization Notes · 近道を探す地図](.github/cover.png)

**Optimization Notes** では、都市を巡る経路を探す実験と、関数の曲面上で候補解が動く様子を調べる実験を試せます。乱数シードを固定すると、同じ実験を繰り返して更新の過程を追えます

## 実験の流れ

巡回セールスマン問題の実験では、まず都市の座標を生成し、訪問順を並べた順列で経路を表します。世代ごとに経路の長さに応じて親を選び、交叉と突然変異で次の世代の経路を作ります。優れた経路はそのまま次世代に残します

数値最適化の実験では、決められた探索範囲内に候補解を配置し、各手法の規則に従って位置を更新しながら、目的関数で評価します。共通の実行スクリプトで乱数シードを設定し、結果を JSON に保存します。経路探索では、世代ごとの経路長の推移もグラフにします

| ファイル | 役割 |
| --- | --- |
| `optimization/genetic_tsp.py` | 経路の符号化、距離計算、選択、交叉、突然変異。優れた経路は独立したコピーとして保存 |
| `optimization/particle_search.py` | 二次関数を目的関数として、粒子の位置と速度を更新 |
| `optimization/wolf_search.py` | 現時点で最良の位置を手がかりに、候補解を座標ごとに更新 |
| `optimization/sine_search.py` | 正弦関数による摂動を加えながらローゼンブロック関数を探索 |
| `optimization/beetle_search.py` | 探索範囲内で位置をランダムに変えて候補解を探索 |
| `optimization/polar_search.py` | 球面関数を対象に、集団の平均位置とランダムな摂動を使って位置を更新 |
| `optimization/demo.py` | 実験条件と乱数シードの設定、JSON の出力、グラフの作成 |
| `tests/test_optimization.py` | 経路の妥当性、優れた経路の保持、返された解と目的関数値の整合性を検証 |

## 実行方法

Python 3.12 の仮想環境で実行します

```sh
python -m pip install -r requirements.txt
python -m optimization.demo --seed 42
python -m unittest discover -s tests -v
```

結果は `results/optimization/` 内の `summary.json` と `convergence.png` に保存されます。出力先を変えるには `--output` を指定します

いずれも学習用に簡略化した実装です。一部の手法では、各個体の過去の最良位置を記録する処理や、反復に応じてパラメータを調整する仕組みを省いているため、論文の再現実験には使えません。目的関数が異なる実験の値は直接比較できません。また、指定した回数の反復が終了しても、大域的最適解への収束は保証されません

<p align="right"><a href="https://github.com/Flapflops3"><img src="./.github/flapflops-signature.png" width="128" alt="Flapflops"></a></p>
