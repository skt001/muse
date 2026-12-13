# Muse Gadget リファレンス索引（スキル同梱版）

出典: Muse Gadget SDK https://github.com/facebookincubator/muse-gadget-sdk (protocols/ のプロトコル文書と linux/ の Python 実装)。ライセンスは Apache-2.0 http://www.apache.org/licenses/LICENSE-2.0 です。著作権表示は各ファイル冒頭の Copyright (c) Meta Platforms, Inc. and affiliates. によります (protocols/PIXEL_AVATAR.md には冒頭表示がありません)。

対象: Muse Gadget SDK の protocols/ と linux/ から再構成した全 280 項目（プロトコル概要、デバイスの自己記述、クラッシュ報告、ケーブルミラー、ピクセルアバター、UI ストリーミング、ビデオストリーミング、BLE コマンド (mgcommands.h)、Linux SDK ガイド、Linux SDK 実装モジュール）。生成日: 2026-12-12。

探し方: 項目名（例 `mg_command_t`、`link.register`、`musegadget.link_client`）でこのファイル内を検索し、該当項目の「同梱ファイル」と見出しを確認してから、対応する分類ファイルの該当見出しを開いてください。ファイル名（スラッグ）ではなく本文の見出し（項目名）で検索してください。

## プロトコル概要 (`protocols/README.md`) — 7 項目 — 同梱ファイル: `overview.md`

- `Protocols` — protocols/README.md — overview.md （見出し: `## Protocols`）
- `Gadget setup over Muse Link` — protocols/README.md — overview.md （見出し: `## Gadget setup over Muse Link`）
- `Which VM a set-up device connects to` — protocols/README.md — overview.md （見出し: `## Which VM a set-up device connects to`）
- `Gadget setup v2` — protocols/README.md — overview.md （見出し: `## Gadget setup v2`）
- `Automated setup tests` — protocols/README.md — overview.md （見出し: `## Automated setup tests`）
- `Security` — protocols/README.md — overview.md （見出し: `## Security`）
- `Skills` — protocols/README.md — overview.md （見出し: `## Skills`）

## デバイスの自己記述 (`protocols/DEVICE.md`) — 5 項目 — 同梱ファイル: `device.md`

- `How a gadget describes itself to Muse` — protocols/DEVICE.md — device.md （見出し: `## How a gadget describes itself to Muse`）
- `Identity in link.register` — protocols/DEVICE.md — device.md （見出し: `## Identity in link.register`）
- `device.guide` — protocols/DEVICE.md — device.md （見出し: `## device.guide`）
- `Guides in this repository` — protocols/DEVICE.md — device.md （見出し: `## Guides in this repository`）
- `Validation and compatibility` — protocols/DEVICE.md — device.md （見出し: `## Validation and compatibility`）

## クラッシュ報告 (`protocols/ERROR_REPORT.md`) — 5 項目 — 同梱ファイル: `error-report.md`

- `How a gadget tells Muse that it crashed` — protocols/ERROR_REPORT.md — error-report.md （見出し: `## How a gadget tells Muse that it crashed`）
- `The message` — protocols/ERROR_REPORT.md — error-report.md （見出し: `## The message`）
- `What it must never carry` — protocols/ERROR_REPORT.md — error-report.md （見出し: `## What it must never carry`）
- `Sending it` — protocols/ERROR_REPORT.md — error-report.md （見出し: `## Sending it`）
- `Compatibility` — protocols/ERROR_REPORT.md — error-report.md （見出し: `## Compatibility`）

## ケーブルミラー (`protocols/MIRROR.md`) — 8 項目 — 同梱ファイル: `mirror.md`

- `Cable mirror protocol` — protocols/MIRROR.md — mirror.md （見出し: `## Cable mirror protocol`）
- `Session` — protocols/MIRROR.md — mirror.md （見出し: `## Session`）
- `Board metadata` — protocols/MIRROR.md — mirror.md （見出し: `## Board metadata`）
- `Board payloads` — protocols/MIRROR.md — mirror.md （見出し: `## Board payloads`）
- `Host payloads` — protocols/MIRROR.md — mirror.md （見出し: `## Host payloads`）
- `Sound` — protocols/MIRROR.md — mirror.md （見出し: `## Sound`）
- `Text input` — protocols/MIRROR.md — mirror.md （見出し: `## Text input`）
- `ESP-Iris` — protocols/MIRROR.md — mirror.md （見出し: `## ESP-Iris`）

## ピクセルアバター (`protocols/PIXEL_AVATAR.md`) — 4 項目 — 同梱ファイル: `pixel-avatar.md`

- `Pixel avatar asset contract (v1)` — protocols/PIXEL_AVATAR.md — pixel-avatar.md （見出し: `## Pixel avatar asset contract (v1)`）
- `Binary pack` — protocols/PIXEL_AVATAR.md — pixel-avatar.md （見出し: `## Binary pack`）
- `Compiler` — protocols/PIXEL_AVATAR.md — pixel-avatar.md （見出し: `## Compiler`）
- `Device integration` — protocols/PIXEL_AVATAR.md — pixel-avatar.md （見出し: `## Device integration`）

## UI ストリーミング (`protocols/UI.md`) — 12 項目 — 同梱ファイル: `ui.md`

- `UI streaming: a phone's picture on a gadget, and the gadget's touch back` — protocols/UI.md — ui.md （見出し: `## UI streaming: a phone's picture on a gadget, and the gadget's touch back`）
- `Trust` — protocols/UI.md — ui.md （見出し: `## Trust`）
- `The picture` — protocols/UI.md — ui.md （見出し: `## The picture`）
- `Square to disc (the fisheye)` — protocols/UI.md — ui.md （見出し: `## Square to disc (the fisheye)`）
- `Touch back` — protocols/UI.md — ui.md （見出し: `## Touch back`）
- `Touch events (app level, both phones)` — protocols/UI.md — ui.md （見出し: `## Touch events (app level, both phones)`）
- `HID (the gadget as a Bluetooth touchscreen or pointer)` — protocols/UI.md — ui.md （見出し: `## HID (the gadget as a Bluetooth touchscreen or pointer)`）
- `The encoder policy` — protocols/UI.md — ui.md （見出し: `## The encoder policy`）
- `Pacing` — protocols/UI.md — ui.md （見出し: `## Pacing`）
- `Still patches and the gadget's frame buffer` — protocols/UI.md — ui.md （見出し: `## Still patches and the gadget's frame buffer`）
- `The gadget's menu, panning and controls` — protocols/UI.md — ui.md （見出し: `## The gadget's menu, panning and controls`）
- `Per gadget` — protocols/UI.md — ui.md （見出し: `## Per gadget`）

## ビデオストリーミング (`protocols/VIDEO.md`) — 17 項目 — 同梱ファイル: `video.md`

- `Video streaming to a gadget: how it works and why` — protocols/VIDEO.md — video.md （見出し: `## Video streaming to a gadget: how it works and why`）
- `The pieces` — protocols/VIDEO.md — video.md （見出し: `## The pieces`）
- `The budget` — protocols/VIDEO.md — video.md （見出し: `## The budget`）
- `Frames` — protocols/VIDEO.md — video.md （見出し: `## Frames`）
- `Wi-Fi` — protocols/VIDEO.md — video.md （見出し: `## Wi-Fi`）
- `Trust` — protocols/VIDEO.md — video.md （見出し: `## Trust`）
- `BLE (mgcommands)` — protocols/VIDEO.md — video.md （見出し: `## BLE (mgcommands)`）
- `The budget` — protocols/VIDEO.md — video.md （見出し: `## The budget`）
- `On the wire` — protocols/VIDEO.md — video.md （見出し: `## On the wire`）
- `Latency and quality` — protocols/VIDEO.md — video.md （見出し: `## Latency and quality`）
- `Measured over BLE` — protocols/VIDEO.md — video.md （見出し: `## Measured over BLE`）
- `Encoding the camera (live)` — protocols/VIDEO.md — video.md （見出し: `## Encoding the camera (live)`）
- `Encoding clips (pre-recorded video)` — protocols/VIDEO.md — video.md （見出し: `## Encoding clips (pre-recorded video)`）
- `Decoding on the ESP32` — protocols/VIDEO.md — video.md （見出し: `## Decoding on the ESP32`）
- `VP8` — protocols/VIDEO.md — video.md （見出し: `## VP8`）
- `Sizes and bitrates` — protocols/VIDEO.md — video.md （見出し: `## Sizes and bitrates`）
- `Checking a change` — protocols/VIDEO.md — video.md （見出し: `## Checking a change`）

## BLE コマンド (mgcommands.h) (`protocols/mgcommands.h`) — 153 項目 — 同梱ファイル: `ble-commands.md`

- `MG_SPEC_VERSION` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SPEC_VERSION`）
- `MG_SERVICE_UUID` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SERVICE_UUID`）
- `MG_CONTROL_UUID` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_CONTROL_UUID`）
- `MG_DATA_UUID` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DATA_UUID`）
- `MG_SERVICE_UUID_LE_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SERVICE_UUID_LE_BYTES`）
- `MG_CONTROL_UUID_LE_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_CONTROL_UUID_LE_BYTES`）
- `MG_DATA_UUID_LE_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DATA_UUID_LE_BYTES`）
- `MG_BAS_SERVICE_UUID16` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_BAS_SERVICE_UUID16`）
- `MG_BAS_BATTERY_LEVEL_UUID16` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_BAS_BATTERY_LEVEL_UUID16`）
- `MG_DIS_SERVICE_UUID16` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DIS_SERVICE_UUID16`）
- `MG_DIS_MANUFACTURER_NAME_UUID16` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DIS_MANUFACTURER_NAME_UUID16`）
- `MG_DIS_MODEL_NUMBER_UUID16` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DIS_MODEL_NUMBER_UUID16`）
- `MG_DIS_SERIAL_NUMBER_UUID16` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DIS_SERIAL_NUMBER_UUID16`）
- `MG_DIS_HARDWARE_REVISION_UUID16` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DIS_HARDWARE_REVISION_UUID16`）
- `MG_DIS_FIRMWARE_REVISION_UUID16` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DIS_FIRMWARE_REVISION_UUID16`）
- `MG_DIS_SOFTWARE_REVISION_UUID16` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DIS_SOFTWARE_REVISION_UUID16`）
- `MG_NUS_SERVICE_UUID` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_NUS_SERVICE_UUID`）
- `MG_NUS_RX_UUID` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_NUS_RX_UUID`）
- `MG_NUS_TX_UUID` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_NUS_TX_UUID`）
- `MG_NUS_SERVICE_UUID_LE_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_NUS_SERVICE_UUID_LE_BYTES`）
- `MG_NUS_RX_UUID_LE_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_NUS_RX_UUID_LE_BYTES`）
- `MG_NUS_TX_UUID_LE_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_NUS_TX_UUID_LE_BYTES`）
- `MG_MIN_ATT_MTU` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_MIN_ATT_MTU`）
- `MG_MAX_ATT_VALUE` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_MAX_ATT_VALUE`）
- `MG_DEVICE_NAME_PREFIX` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_DEVICE_NAME_PREFIX`）
- `MG_AUDIO_DEFAULT_SAMPLE_RATE_HZ` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_AUDIO_DEFAULT_SAMPLE_RATE_HZ`）
- `MG_AUDIO_DEFAULT_CHANNELS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_AUDIO_DEFAULT_CHANNELS`）
- `MG_LC3_DEFAULT_FRAME_US` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_LC3_DEFAULT_FRAME_US`）
- `MG_LC3_DEFAULT_FRAME_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_LC3_DEFAULT_FRAME_BYTES`）
- `MG_LC3_HIGH_SAMPLE_RATE_HZ` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_LC3_HIGH_SAMPLE_RATE_HZ`）
- `MG_LC3_MIN_FRAME_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_LC3_MIN_FRAME_BYTES`）
- `MG_LC3_MAX_FRAME_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_LC3_MAX_FRAME_BYTES`）
- `MG_CAPTURE_DEFAULT_BITRATE_KBPS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_CAPTURE_DEFAULT_BITRATE_KBPS`）
- `musegadgets BLE Protocol` — protocols/mgcommands.h — ble-commands.md （見出し: `## musegadgets BLE Protocol`）
- `Advertising` — protocols/mgcommands.h — ble-commands.md （見出し: `## Advertising`）
- `GATT Service Definition` — protocols/mgcommands.h — ble-commands.md （見出し: `## GATT Service Definition`）
- `Protocol Overview` — protocols/mgcommands.h — ble-commands.md （見出し: `## Protocol Overview`）
- `Connection flow` — protocols/mgcommands.h — ble-commands.md （見出し: `## Connection flow`）
- `Push-to-talk` — protocols/mgcommands.h — ble-commands.md （見出し: `## Push-to-talk`）
- `Settings reports` — protocols/mgcommands.h — ble-commands.md （見出し: `## Settings reports`）
- `Assistant state` — protocols/mgcommands.h — ble-commands.md （見出し: `## Assistant state`）
- `Audio formats (Data payloads for each mg_data_type_t)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Audio formats (Data payloads for each mg_data_type_t)`）
- `Capture formats` — protocols/mgcommands.h — ble-commands.md （見出し: `## Capture formats`）
- `Audio playback (client -> device)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Audio playback (client -> device)`）
- `Video streaming (client -> device)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Video streaming (client -> device)`）
- `Live call` — protocols/mgcommands.h — ble-commands.md （見出し: `## Live call`）
- `Live call subtitles (live calls only; test-vectors/ mg-subtitle-v1.json and mg_subtitle_ref.py are the reference)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Live call subtitles (live calls only; test-vectors/ mg-subtitle-v1.json and mg_subtitle_ref.py are the reference)`）
- `UI streaming (client -> device)` — protocols/mgcommands.h — ble-commands.md （見出し: `## UI streaming (client -> device)`）
- `Still images (client -> device)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Still images (client -> device)`）
- `UI input (device -> client)` — protocols/mgcommands.h — ble-commands.md （見出し: `## UI input (device -> client)`）
- `Token proof` — protocols/mgcommands.h — ble-commands.md （見出し: `## Token proof`）
- `Recovery mode` — protocols/mgcommands.h — ble-commands.md （見出し: `## Recovery mode`）
- `Throughput test (a bench command)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Throughput test (a bench command)`）
- `Device session (the device's own VM session over BLE)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Device session (the device's own VM session over BLE)`）
- `Skills (superseded by the device session)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Skills (superseded by the device session)`）
- `Clock (device actions, numbered as in the legacy protocol)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Clock (device actions, numbered as in the legacy protocol)`）
- `Haptics (device actions, numbered as in the legacy protocol)` — protocols/mgcommands.h — ble-commands.md （見出し: `## Haptics (device actions, numbered as in the legacy protocol)`）
- `Link modes` — protocols/mgcommands.h — ble-commands.md （見出し: `## Link modes`）
- `Offline clips` — protocols/mgcommands.h — ble-commands.md （見出し: `## Offline clips`）
- `mg_command_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_command_t`）
- `mg_data_type_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_data_type_t`）
- `mg_gesture_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_gesture_t`）
- `mg_error_data_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_error_data_t`）
- `mg_error_code_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_error_code_t`）
- `mg_setting_parameter_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_setting_parameter_t`）
- `MG_CLIENT_NAME_MAX` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_CLIENT_NAME_MAX`）
- `MG_CLIENT_APP_FIELD_MAX` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_CLIENT_APP_FIELD_MAX`）
- `mg_link_mode_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_link_mode_t`）
- `mg_assistant_state_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_assistant_state_t`）
- `mg_battery_status_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_battery_status_flag_t`）
- `mg_device_action_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_device_action_t`）
- `mg_live_call_feature_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_live_call_feature_t`）
- `mg_clock_flags_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_clock_flags_t`）
- `mg_throughput_test_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_throughput_test_t`）
- `MG_HAPTIC_MOTOR_ALL` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_HAPTIC_MOTOR_ALL`）
- `MG_HAPTIC_MAX_STEPS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_HAPTIC_MAX_STEPS`）
- `MG_HAPTIC_MAX_ON_MS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_HAPTIC_MAX_ON_MS`）
- `MG_HAPTIC_MAX_PATTERN_MS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_HAPTIC_MAX_PATTERN_MS`）
- `MG_HAPTIC_MAX_REQUEST_MS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_HAPTIC_MAX_REQUEST_MS`）
- `MG_HAPTIC_REPEAT_GAP_MS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_HAPTIC_REPEAT_GAP_MS`）
- `MG_HAPTIC_DUTY_WINDOW_MS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_HAPTIC_DUTY_WINDOW_MS`）
- `MG_HAPTIC_DUTY_MAX_ON_MS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_HAPTIC_DUTY_MAX_ON_MS`）
- `MG_HAPTIC_MINUTE_MAX_ON_MS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_HAPTIC_MINUTE_MAX_ON_MS`）
- `mg_haptic_actuator_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_haptic_actuator_t`）
- `mg_haptic_actuator_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_haptic_actuator_flag_t`）
- `mg_haptic_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_haptic_flag_t`）
- `mg_haptic_kind_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_haptic_kind_t`）
- `mg_haptic_preset_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_haptic_preset_t`）
- `mg_haptic_status_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_haptic_status_t`）
- `mg_haptic_reason_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_haptic_reason_t`）
- `mg_device_mode_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_device_mode_t`）
- `mg_recovery_reason_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_recovery_reason_t`）
- `mg_recovery_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_recovery_flag_t`）
- `MG_TOKEN_PROOF_NONCE_LEN` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_TOKEN_PROOF_NONCE_LEN`）
- `MG_TOKEN_PROOF_MAC_LEN` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_TOKEN_PROOF_MAC_LEN`）
- `mg_token_proof_command_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_token_proof_command_t`）
- `MG_SKILL_MAX_REQUEST` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SKILL_MAX_REQUEST`）
- `MG_SKILL_MAX_RESULT` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SKILL_MAX_RESULT`）
- `MG_SKILL_NAME_MAX` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SKILL_NAME_MAX`）
- `MG_SKILL_DESCRIPTION_MAX` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SKILL_DESCRIPTION_MAX`）
- `MG_SKILL_DEFAULT_TIMEOUT_MS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SKILL_DEFAULT_TIMEOUT_MS`）
- `MG_SKILL_LIST_CHUNK_HEADER` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SKILL_LIST_CHUNK_HEADER`）
- `MG_SKILL_INVOKE_HEADER` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SKILL_INVOKE_HEADER`）
- `mg_skill_command_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_skill_command_t`）
- `MG_SESSION_VERSION` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SESSION_VERSION`）
- `MG_SESSION_MIN_MESSAGE` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SESSION_MIN_MESSAGE`）
- `MG_SESSION_MAX_MESSAGE` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SESSION_MAX_MESSAGE`）
- `MG_SESSION_MAX_CREDENTIALS` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SESSION_MAX_CREDENTIALS`）
- `MG_SESSION_SAVED_HASH_LEN` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SESSION_SAVED_HASH_LEN`）
- `MG_SESSION_FIRST_HEADER` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SESSION_FIRST_HEADER`）
- `MG_SESSION_DATA_HEADER` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SESSION_DATA_HEADER`）
- `mg_session_command_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_session_command_t`）
- `mg_session_state_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_session_state_t`）
- `mg_session_data_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_session_data_flag_t`）
- `mg_session_cap_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_session_cap_t`）
- `mg_session_hello_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_session_hello_flag_t`）
- `mg_stream_audio_command_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_stream_audio_command_t`）
- `mg_stream_audio_capability_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_stream_audio_capability_t`）
- `mg_stream_audio_parameter_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_stream_audio_parameter_t`）
- `mg_stream_audio_buffer_action_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_stream_audio_buffer_action_t`）
- `mg_live_call_request_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_live_call_request_t`）
- `mg_live_call_state_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_live_call_state_t`）
- `mg_live_call_failure_reason_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_live_call_failure_reason_t`）
- `MG_SUBTITLE_CAPS_VERSION` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SUBTITLE_CAPS_VERSION`）
- `mg_subtitle_command_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_subtitle_command_t`）
- `mg_subtitle_capability_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_subtitle_capability_flag_t`）
- `mg_subtitle_timing_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_subtitle_timing_t`）
- `mg_subtitle_words_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_subtitle_words_flag_t`）
- `mg_subtitle_clear_reason_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_subtitle_clear_reason_t`）
- `MG_SUBTITLE_SHOW_NOW` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SUBTITLE_SHOW_NOW`）
- `MG_SUBTITLE_WORDS_HEADER` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SUBTITLE_WORDS_HEADER`）
- `MG_SUBTITLE_WORD_HEADER` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SUBTITLE_WORD_HEADER`）
- `MG_SUBTITLE_MAX_WORD_BYTES` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_SUBTITLE_MAX_WORD_BYTES`）
- `mg_stream_video_command_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_stream_video_command_t`）
- `mg_image_status_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_image_status_t`）
- `mg_image_report_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_image_report_flag_t`）
- `mg_stream_video_capability_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_stream_video_capability_t`）
- `mg_stream_video_capability_flag_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_stream_video_capability_flag_t`）
- `mg_video_still_format_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_video_still_format_t`）
- `mg_video_content_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_video_content_t`）
- `mg_stream_video_parameter_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_stream_video_parameter_t`）
- `mg_ui_input_command_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_ui_input_command_t`）
- `MG_TOUCH_ID_PAN` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_TOUCH_ID_PAN`）
- `mg_ui_control_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_ui_control_t`）
- `mg_ui_input_feature_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_ui_input_feature_t`）
- `mg_touch_action_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_touch_action_t`）
- `mg_hid_mode_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_hid_mode_t`）
- `mg_hid_map_flags_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_hid_map_flags_t`）
- `mg_hid_status_flags_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_hid_status_flags_t`）
- `MG_VIDEO_FRAME_MAGIC` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_VIDEO_FRAME_MAGIC`）
- `MG_VIDEO_FRAME_HEADER_LEN` — protocols/mgcommands.h — ble-commands.md （見出し: `## MG_VIDEO_FRAME_HEADER_LEN`）
- `mg_video_frame_flags_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_video_frame_flags_t`）
- `mg_audio_queue_command_t` — protocols/mgcommands.h — ble-commands.md （見出し: `## mg_audio_queue_command_t`）

## Linux SDK ガイド (`linux/README.md`) — 21 項目 — 同梱ファイル: `linux-guide.md`

- `Linux Device SDK` — linux/README.md — linux-guide.md （見出し: `## Linux Device SDK`）
- `What you need` — linux/README.md — linux-guide.md （見出し: `## What you need`）
- `Install` — linux/README.md — linux-guide.md （見出し: `## Install`）
- `Behind a proxy` — linux/README.md — linux-guide.md （見出し: `## Behind a proxy`）
- `Set it up with Muse` — linux/README.md — linux-guide.md （見出し: `## Set it up with Muse`）
- `What Muse can do` — linux/README.md — linux-guide.md （見出し: `## What Muse can do`）
- `Realtime voice (WAV first)` — linux/README.md — linux-guide.md （見出し: `## Realtime voice (WAV first)`）
- `Video calls` — linux/README.md — linux-guide.md （見出し: `## Video calls`）
- `Optional Hey Muse wake word` — linux/README.md — linux-guide.md （見出し: `## Optional Hey Muse wake word`）
- `Lifecycle diagnostics` — linux/README.md — linux-guide.md （見出し: `## Lifecycle diagnostics`）
- `Streaming API` — linux/README.md — linux-guide.md （見出し: `## Streaming API`）
- `History and user-VM files` — linux/README.md — linux-guide.md （見出し: `## History and user-VM files`）
- `Hack and extend it` — linux/README.md — linux-guide.md （見出し: `## Hack and extend it`）
- `Add your own commands` — linux/README.md — linux-guide.md （見出し: `## Add your own commands`）
- `Community device notes` — linux/README.md — linux-guide.md （見出し: `## Community device notes`）
- `Manage it` — linux/README.md — linux-guide.md （見出し: `## Manage it`）
- `Root CAs` — linux/README.md — linux-guide.md （見出し: `## Root CAs`）
- `Develop` — linux/README.md — linux-guide.md （見出し: `## Develop`）
- `Community` — linux/README.md — linux-guide.md （見出し: `## Community`）
- `License` — linux/README.md — linux-guide.md （見出し: `## License`）
- `Linux gadget` — linux/src/musegadget/data/guide.md — linux-guide.md （見出し: `## Linux gadget`）

## Linux SDK 実装モジュール (`linux/src/musegadget/`) — 48 項目 — 同梱ファイル: `linux-sdk.md`

- `musegadget` — linux/src/musegadget/__init__.py — linux-sdk.md （見出し: `## musegadget`）
- `musegadget.__main__` — linux/src/musegadget/__main__.py — linux-sdk.md （見出し: `## musegadget.__main__`）
- `musegadget.ble_framing` — linux/src/musegadget/ble_framing.py — linux-sdk.md （見出し: `## musegadget.ble_framing`）
- `musegadget.ble_server` — linux/src/musegadget/ble_server.py — linux-sdk.md （見出し: `## musegadget.ble_server`）
- `musegadget.ble_setup` — linux/src/musegadget/ble_setup.py — linux-sdk.md （見出し: `## musegadget.ble_setup`）
- `musegadget.cli` — linux/src/musegadget/cli.py — linux-sdk.md （見出し: `## musegadget.cli`）
- `musegadget.commands` — linux/src/musegadget/commands.py — linux-sdk.md （見出し: `## musegadget.commands`）
- `musegadget.config` — linux/src/musegadget/config.py — linux-sdk.md （見出し: `## musegadget.config`）
- `musegadget.device_guide` — linux/src/musegadget/device_guide.py — linux-sdk.md （見出し: `## musegadget.device_guide`）
- `musegadget.doctor` — linux/src/musegadget/doctor.py — linux-sdk.md （見出し: `## musegadget.doctor`）
- `musegadget.error_report` — linux/src/musegadget/error_report.py — linux-sdk.md （見出し: `## musegadget.error_report`）
- `musegadget.executor` — linux/src/musegadget/executor.py — linux-sdk.md （見出し: `## musegadget.executor`）
- `musegadget.fileops` — linux/src/musegadget/fileops.py — linux-sdk.md （見出し: `## musegadget.fileops`）
- `musegadget.identity` — linux/src/musegadget/identity.py — linux-sdk.md （見出し: `## musegadget.identity`）
- `musegadget.link_client` — linux/src/musegadget/link_client.py — linux-sdk.md （見出し: `## musegadget.link_client`）
- `musegadget.muse_api` — linux/src/musegadget/muse_api.py — linux-sdk.md （見出し: `## musegadget.muse_api`）
- `musegadget.muse_turn` — linux/src/musegadget/muse_turn.py — linux-sdk.md （見出し: `## musegadget.muse_turn`）
- `musegadget.network` — linux/src/musegadget/network.py — linux-sdk.md （見出し: `## musegadget.network`）
- `musegadget.noise` — linux/src/musegadget/noise/__init__.py — linux-sdk.md （見出し: `## musegadget.noise`）
- `musegadget.noise._proto` — linux/src/musegadget/noise/_proto.py — linux-sdk.md （見出し: `## musegadget.noise._proto`）
- `musegadget.noise.envelope` — linux/src/musegadget/noise/envelope.py — linux-sdk.md （見出し: `## musegadget.noise.envelope`）
- `musegadget.noise.framing` — linux/src/musegadget/noise/framing.py — linux-sdk.md （見出し: `## musegadget.noise.framing`）
- `musegadget.noise.noise_xx` — linux/src/musegadget/noise/noise_xx.py — linux-sdk.md （見出し: `## musegadget.noise.noise_xx`）
- `musegadget.noise.transport` — linux/src/musegadget/noise/transport.py — linux-sdk.md （見出し: `## musegadget.noise.transport`）
- `musegadget.pair` — linux/src/musegadget/pair.py — linux-sdk.md （見出し: `## musegadget.pair`）
- `musegadget.pairing` — linux/src/musegadget/pairing.py — linux-sdk.md （見出し: `## musegadget.pairing`）
- `musegadget.reaper` — linux/src/musegadget/reaper.py — linux-sdk.md （見出し: `## musegadget.reaper`）
- `musegadget.rtc` — linux/src/musegadget/rtc/__init__.py — linux-sdk.md （見出し: `## musegadget.rtc`）
- `musegadget.rtc.join` — linux/src/musegadget/rtc/join.py — linux-sdk.md （見出し: `## musegadget.rtc.join`）
- `musegadget.rtc.media` — linux/src/musegadget/rtc/media.py — linux-sdk.md （見出し: `## musegadget.rtc.media`）
- `musegadget.rtc.opus` — linux/src/musegadget/rtc/opus.py — linux-sdk.md （見出し: `## musegadget.rtc.opus`）
- `musegadget.rtc.rtp` — linux/src/musegadget/rtc/rtp.py — linux-sdk.md （見出し: `## musegadget.rtc.rtp`）
- `musegadget.rtc.srtp` — linux/src/musegadget/rtc/srtp.py — linux-sdk.md （見出し: `## musegadget.rtc.srtp`）
- `musegadget.rtc.stun` — linux/src/musegadget/rtc/stun.py — linux-sdk.md （見出し: `## musegadget.rtc.stun`）
- `musegadget.server_hosts` — linux/src/musegadget/server_hosts.py — linux-sdk.md （見出し: `## musegadget.server_hosts`）
- `musegadget.service` — linux/src/musegadget/service.py — linux-sdk.md （見出し: `## musegadget.service`）
- `musegadget.streaming` — linux/src/musegadget/streaming.py — linux-sdk.md （見出し: `## musegadget.streaming`）
- `musegadget.terminal_chat` — linux/src/musegadget/terminal_chat.py — linux-sdk.md （見出し: `## musegadget.terminal_chat`）
- `musegadget.terminal_chat_ui` — linux/src/musegadget/terminal_chat_ui.py — linux-sdk.md （見出し: `## musegadget.terminal_chat_ui`）
- `musegadget.tls` — linux/src/musegadget/tls.py — linux-sdk.md （見出し: `## musegadget.tls`）
- `musegadget.video_call` — linux/src/musegadget/video_call.py — linux-sdk.md （見出し: `## musegadget.video_call`）
- `musegadget.voice_audio` — linux/src/musegadget/voice_audio.py — linux-sdk.md （見出し: `## musegadget.voice_audio`）
- `musegadget.voice_call` — linux/src/musegadget/voice_call.py — linux-sdk.md （見出し: `## musegadget.voice_call`）
- `musegadget.voice_gate` — linux/src/musegadget/voice_gate.py — linux-sdk.md （見出し: `## musegadget.voice_gate`）
- `musegadget.voice_video` — linux/src/musegadget/voice_video.py — linux-sdk.md （見出し: `## musegadget.voice_video`）
- `musegadget.wakeword` — linux/src/musegadget/wakeword.py — linux-sdk.md （見出し: `## musegadget.wakeword`）
- `musegadget.wakeword_check` — linux/src/musegadget/wakeword_check.py — linux-sdk.md （見出し: `## musegadget.wakeword_check`）
- `musegadget.wakeword_input` — linux/src/musegadget/wakeword_input.py — linux-sdk.md （見出し: `## musegadget.wakeword_input`）
