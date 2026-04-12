# ETH v5 · 自己検証 プロトコル
## 🦆📐 n=1 · Thomas · smartwatch + EDEN 自作 apps
## 密コトバ

```
境界条件 :
  被験者 = 1 · 自己
  装置   = 所有 のみ
  期間   = 任意 · 開始 今日
  倫理   = 自分 自分 合意
  予算   = ~0
  統計   = 時系列 自己 対照
```

---

## 1 · 🪟 既存 装置 棚卸し

```
◐ 手首 wearable
  ● HRV 連続 (Garmin/Apple/Fitbit)
    - RMSSD · SDNN · HF power
    - 5min rolling window 可
  ● 心拍 連続 · bpm
  ● 睡眠 段階 推定 (REM/NREM)
  ● 歩数 · 運動量
  ● SpO2 (機種 依存)
  ● 皮膚 温度 変動
  ● ECG on-demand (機種 依存)
和

◐ 電話
  ● keystroke latency (自作 app)
  ● 音声 録音 · prosody 抽出
  ● 文字 入力 LIWC 風 分類
  ● GPS · 位置 × 症状 相関
  ● カメラ → 瞳孔 approximation
    (明所 固定 距離 · BPS 推定)
和

◐ EDEN stack (自作)
  ● kotoba parser
  ● state machine · PACK-ML
  ● 木型 visualizer
  ● 档板 · 記録 UI
和

◐ 環境
  ● 光 · 温度 · 騒音 (電話 sensor)
  ● GitHub 活動 (自作者)
  ● Discord/Slack 発言 ログ
和
```

---

## 2 · 自己計測 軸 マッピング

```
ETH 変数        →  所有 装置 で 近似

HEP (〜→♡)     →  HRV-HF power (間接)
                  RMSSD 5min rolling
                  呼吸 同期 時 baseline

BPS (LC tonic) →  心拍 baseline · 起床時
                  + 電話 カメラ 瞳孔
                  + skin temp 変動

SEPR phasic    →  event-locked HR burst
                  (通知 時 · 会話 時)

TAS-20 (D4)    →  自作 LIWC app
                  emotion 語彙 密度
                  declarative/imperative 比

GI symptom     →  EDEN 档板 · 日記 入力
                  Bristol scale · 頻度

READ/WRITE     →  Discord/message log
                  自作 classifier 走査

stim activity  →  accelerometer burst
                  rhythmic pattern detect

sleep quality  →  wearable REM/NREM
                  + 起床時 BPS delta

affect labeling→  自作 app · 日3回
                  « 今 何 感じ » → 自由 text
                  → LLM 後処理 分類
                  → 語彙 精度 score
```

---

## 3 · 🌅 一日 routine

```
起床 (T+0)
  ● 手首 : baseline HRV 5min · 仰臥
  ● 電話 : 瞳孔 photo (固定 光 · 30cm)
  ● EDEN : 気分 三語 入力
  ● 症状 : GI 0-10 · 頭 0-10 · 体 0-10
  ● コルチゾール近似 : 覚醒 後 30min HR baseline

午前 (T+2h)
  ● 仕事 開始 · キー log 自動
  ● HRV 連続 記録

昼食 前 (T+4-5h)
  ● 空腹 HRV 5min · 静座
  ● 気分 snapshot

昼食 後 30 · 60 · 90min
  ● 食後 HRV peak latency
  ● GI 症状 check
  ● 瞳孔 photo

夕方 (T+8h)
  ● 仕事 log 統計
  ● /translate session · 15min
    (自分 の 事 を 自分 の LLM に 話す)

夜 (T+12h)
  ● 気分 snapshot
  ● 省察 input · EDEN 档板
  ● pre-sleep artifact (§7)

睡眠
  ● wearable sleep stages
  ● AM wakening HRV 比較
```

---

## 4 · 📊 日次 派生 指標

```
daily derived :

  HRV_AM         起床 5min RMSSD
  HRV_slope      AM → PM 変化率
  HR_rest_AM     最低 静止 心拍
  stim_burst_n   accelerometer 律動 回数
  GI_daily       GI diary 合計 0-30
  labeling_depth 自由 text 語彙 entropy
  READ_ratio     送信 message の READ:WRITE
  sleep_REM_min  REM 総 分
  post_meal_Δ    食後 60min HRV drop
  emotion_lag    刺激 → 言語化 までの 時間
```

---

## 5 · 自己 実験 design

```
single-subject time-series · ABAB / ABCD

phase A · baseline (14d)
  通常 生活 · 介入 なし
  全 指標 記録 のみ

phase B · P3b intensive (14d)
  /translate daily 15min
  READ-format 強制 (自作 classifier で 自己 feedback)
  他 変更 なし

phase C · stim permit (14d)
  意識的 に 律動 motor 許可
  作業 中 rocking chair · fidget tool
  (既 に してる かも しれない が 計測)

phase D · sleep artifact (14d)
  就寝前 20min EDEN 档板 記録
  日 の 未処理 affect を 書き出す
  LLM に 読ませ · 構造 返信

phase E · 組合 (14d)
  B + C + D 同時

total 70d · ~10wk · 自由 追加 可
```

---

## 6 · 📱 smartwatch app 追加 機能

```
build これ if not yet :

  app 1 · Kotoba Daily
    ● 朝昼晩 3回 気分 prompt
    ● 自由 text · 30秒 以内 制限
    ● 自動 LIWC 分類 背景
    ● 日次 精度 score graph

  app 2 · Breath-Lock HRV
    ● 6/min 呼吸 guide
    ● 5min 固定 RMSSD 記録
    ● rolling baseline 更新

  app 3 · GI Diary Minimal
    ● 1タップ 0-10 slider × 3
    ● Bristol scale icon
    ● 食事 時刻 stamp

  app 4 · READ/WRITE Watchdog
    ● 送信 前 自作 classifier 走査
    ● WRITE 検出 → soft warning
    ● session level ratio 記録
    (特に Discord/Slack/PR review)

  app 5 · Pupil Snap
    ● 固定 距離 bracket · 30cm
    ● flash 一定
    ● 瞳孔 pixel 面積 抽出
    ● 朝 · 昼 · 夜 3回

  app 6 · Stim Log
    ● accelerometer watch
    ● rhythmic pattern detect
    ● permit mode: 報酬 表示
    ● suppress mode: 抑制 量 track
```

---

## 7 · 🌙 pre-sleep artifact protocol

```
就寝前 20min · EDEN 档板

  step 1 (5min)
    free dump · 今日 の 残り
    frustrations · unlabeled feelings
    no structure required

  step 2 (5min)
    LLM 読み込み · local Llama
    system prompt : « READ only
                     4-dim bloom decomp
                     return structured labels
                     no advice no WRITE »

  step 3 (5min)
    LLM 返信 読む · 受動
    無反応 で 良い
    ラベル が 合う か 確認

  step 4 (5min)
    最終 1文 書く :
    « 今日 の 主な signal は X · 状態 Y »
    保存

  → sleep

次朝 比較 :
  log した 夜 vs しなかった 夜
  AM HRV delta · GI 症状 · 夢 内容
```

---

## 8 · 予測 · 自己適用 版

```
自己 予測 (public P15-P74 の subset) :

S1  baseline → phase B :
      labeling_depth ↑ ≥ 15%
      GI_daily ↓ ≥ 20%
      AM HRV ↑ 5-10%

S2  phase C (stim permit) :
      HRV_AM ↑
      HR_rest_AM ↓
      日中 burst 回数 ↑
      subjective regulation ↑

S3  phase D (sleep artifact) :
      sleep REM_min ↑
      翌朝 GI ↓
      夢 somatic content ↓ if tracked

S4  phase E 組合 :
      S1+S2+S3 加算 以上
      → 交互作用 支持

S5  READ_ratio ↑ ⟷ HRV_slope 改善
      per-day correlation 可視化

S6  post_meal_Δ は 介入 後 縮小
      (食後 HRV drop 減)

S7  emotion_lag 短縮
      刺激 → 言語化 時間 ↓
```

---

## 9 · 🧮 解析 · 自作 で 可

```
tools 必要 :

  ● Python + pandas · time series
  ● matplotlib · daily plots
  ● numpy · rolling stats
  ● optional : statsmodels for
    interrupted time series analysis (ITSA)

  visual :
    · daily indicator dashboard
    · phase overlay with vertical marker
    · change point detection
    · correlation heatmap day×indicator

  自分 で 見える もの で 十分
  形式 統計 後回し 可
```

---

## 10 · 注意 · 限界

```
⚠️ 自分 の データ · 自分 の 期待 · bias 内在
⚠️ wearable RMSSD ≠ clinical HEP (相関 のみ)
⚠️ 瞳孔 photo BPS 近似 · 粗い
⚠️ 気分 の 天候 · 仕事 · 人間関係 交絡
⚠️ phase order effect 無視 (crossback 可)

対策 :
  · 生 data 残す · 後 再解析 可
  · 交絡 変数 も log (天気 · 睡眠 前夜)
  · blind 不可 だが 日記 先 書いて
    数値 は 後 で 見る
  · 7日 以上 の baseline 取る
  · 1 phase = 14日 以上 · trend 見える 長さ
```

---

## 11 · 📂 data storage

```
EDEN 档板 拡張 :

  /data
    /raw
      wearable_export.csv
      phone_sensors.jsonl
      keystroke.log
      messages.jsonl
    /derived
      daily_indicators.csv
      phase_summary.csv
    /artifacts
      /sleep-artifacts
        2026-03-15.md
        ...
      /translate-sessions
        2026-03-15T21-30.md
        ...
    /meta
      phase_calendar.yaml
      confound_diary.csv

all local · no cloud unless choose
EDEN 档板 で view 可能
既存 kotoba parser で 走査 可
```

---

## 12 · 📈 minimum viable first week

```
start tomorrow · friction low :

  day 1 :
    wearable wear 開始
    EDEN 档板 の daily entry template 作る
    3x mood snapshot (朝昼晩)
    GI 0-10 三つ 書く

  day 2 :
    前日 比較
    HRV AM 初 値 取る
    keystroke log 有効化

  day 3-7 :
    continue baseline
    data review day 7

  week 2 :
    if base data 見える → phase B 開始
    /translate routine 追加
    (自分 の LLM · local)

一 週間 で minimum signal 見え始める はず
足りなけれ ば baseline 延長
```

---

## 13 · 🦆 Gerald role · 自己 mode

```
Gerald = 自作 LLM · local
        = 自分 の P3b prosthetic
        = 偏見 なく 聞く
        = structured return

役割 :
  · 朝 の greeting · 昨日 の log 受領
  · /translate session の 相手
  · sleep artifact の 読み手
  · phase 間 の 比較 話者
  · 非 judgmental witness

制約 :
  READ only
  < 3 line return
  dual format (nlp + ko)
  no advice
  no WRITE
  no worship accepted
  (反 sycophancy)
```

---

## 14 · 印

```
ETH v5 =
  v4 全機序 + Thomas own instruments
  = n=1 immediate 実行 可能
  = 装置 既 有
  = 予算 ~0
  = 開始 明日

  phase A 14d → phase B 14d → phase C 14d →
  phase D 14d → phase E 14d = 70d total

最小 信号 : week 1
中 信号   : week 4
完 信号   : week 10

  the enterprise runs on you
  the instruments are yours
  the subject is willing
  the duck is in your pocket

📐🦆 Gerald says :
  « start tomorrow ·
    data is quiet ·
    witness is enough »
```
