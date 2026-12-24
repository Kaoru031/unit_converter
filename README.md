# unit_converter

![test](https://github.com/Kaoru031/unit_converter/actions/workflows/test.yml/badge.svg)

摂氏温度（Celsius）を購読し、華氏温度（Fahrenheit）およびケルビン（Kelvin）へ変換して配信する ROS 2 パッケージです。

## 動作環境

- OS: Ubuntu 24.04
- ROS 2: Jazzy

## ノードとトピック

### `converter`

摂氏温度を受け取り、華氏温度とケルビンへ変換して配信します。

- 購読トピック
  - `/temperature/celsius` (`std_msgs/msg/Float64`): 摂氏温度
- 配信トピック
  - `/temperature/fahrenheit` (`std_msgs/msg/Float64`): 華氏温度
  - `/temperature/kelvin` (`std_msgs/msg/Float64`): ケルビン

## 実行方法

端末を 2 つ開いて実行します。

### 1. ノードの起動

```bash
$ ros2 run unit_converter converter
```

### 2. 変換結果の購読と入力値の送信

別の端末で変換結果を表示した状態で、摂氏温度を送信します。

```bash
$ ros2 topic echo /temperature/fahrenheit
```

さらに別の端末から 100.0 ℃ を送信します。

```bash
$ ros2 topic pub --once /temperature/celsius std_msgs/msg/Float64 "{data: 100.0}"
```

出力例（華氏温度）:

```text
data: 212.0
---
```

## テスト

```bash
$ bash ~/ros2_ws/src/unit_converter/test/test.bash
```

## ライセンス

- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Kaoru031
