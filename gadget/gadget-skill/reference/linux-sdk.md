# Linux SDK 実装モジュール

出典: Muse Gadget SDK https://github.com/facebookincubator/muse-gadget-sdk (protocols/ のプロトコル文書と linux/ の Python 実装)。ライセンスは Apache-2.0 http://www.apache.org/licenses/LICENSE-2.0 です。著作権表示は各ファイル冒頭の Copyright (c) Meta Platforms, Inc. and affiliates. によります (protocols/PIXEL_AVATAR.md には冒頭表示がありません)。

出典ファイル: `linux/src/musegadget/`（48 項目）。項目は出典の出現順です。各項目の冒頭に出典ファイルと項目スラッグを示します。生成日: 2026-12-12。

## musegadget

<!-- source: linux/src/musegadget/__init__.py -->
<!-- item: musegadget -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget`

### 説明

Linux Device SDK.

<!-- /item: musegadget -->

## musegadget.__main__

<!-- source: linux/src/musegadget/__main__.py -->
<!-- item: musegadget____main__ -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.__main__`

### 説明

この項目に、付随する説明コメントや docstring は出典ファイルにありません。定義そのものが意味の根拠です。

<!-- /item: musegadget____main__ -->

## musegadget.ble_framing

<!-- source: linux/src/musegadget/ble_framing.py -->
<!-- item: musegadget__ble_framing -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.ble_framing`

### 説明

Chunked framing for messages larger than one BLE packet.

Both directions use the same frame: ``0xFE``, chunk index, total chunks,
then a payload fragment. A write or notification that does not start with
``0xFE`` is a complete, unchunked message.

### 公開シンボル

- `CHUNK_MAGIC` (定数) — `CHUNK_MAGIC = 254`
  docstring・直前のコメントはありません。
- `HEADER_BYTES` (定数) — `HEADER_BYTES = 3`
  docstring・直前のコメントはありません。
- `MAX_PACKET_BYTES` (定数) — `MAX_PACKET_BYTES = 160`
  docstring・直前のコメントはありません。
- `MAX_CHUNKS` (定数) — `MAX_CHUNKS = 255`
  docstring・直前のコメントはありません。
- `MAX_MESSAGE_BYTES` (定数) — `MAX_MESSAGE_BYTES = 8192`
  docstring・直前のコメントはありません。
- `DEFAULT_ATT_MTU` (定数) — `DEFAULT_ATT_MTU = 23`
  docstring・直前のコメントはありません。
- `CHUNK_STAGGER_S` (定数) — `CHUNK_STAGGER_S = 0.05`
  docstring・直前のコメントはありません。
- `encode_chunks` (関数) — `encode_chunksdata: bytes, mtu: int=DEFAULT_ATT_MTU -> list[bytes]`
  Split ``data`` into framed packets that fit one notification at ``mtu``.
- `ChunkAssembler` (クラス) — `class ChunkAssembler`
  Reassemble chunked writes, strictly in order.

  Index 0, or a change in the total, starts a new message. An out-of-order
  chunk or an oversize message discards what has been collected.

<!-- /item: musegadget__ble_framing -->

## musegadget.ble_server

<!-- source: linux/src/musegadget/ble_server.py -->
<!-- item: musegadget__ble_server -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.ble_server`

### 説明

BlueZ GATT peripheral for Muse Gadget setup.

Advertises the setup service and exposes two characteristics: RX (the phone
writes commands) and TX (the device notifies responses). Runs a GLib main
loop on the calling thread; ``send_packets`` must be called from another
thread because it paces notifications.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `BLUEZ_SERVICE` (定数) — `BLUEZ_SERVICE = 'org.bluez'`
  docstring・直前のコメントはありません。
- `DBUS_OM_IFACE` (定数) — `DBUS_OM_IFACE = 'org.freedesktop.DBus.ObjectManager'`
  docstring・直前のコメントはありません。
- `DBUS_PROP_IFACE` (定数) — `DBUS_PROP_IFACE = 'org.freedesktop.DBus.Properties'`
  docstring・直前のコメントはありません。
- `GATT_MANAGER_IFACE` (定数) — `GATT_MANAGER_IFACE = 'org.bluez.GattManager1'`
  docstring・直前のコメントはありません。
- `GATT_SERVICE_IFACE` (定数) — `GATT_SERVICE_IFACE = 'org.bluez.GattService1'`
  docstring・直前のコメントはありません。
- `GATT_CHRC_IFACE` (定数) — `GATT_CHRC_IFACE = 'org.bluez.GattCharacteristic1'`
  docstring・直前のコメントはありません。
- `LE_ADV_MANAGER_IFACE` (定数) — `LE_ADV_MANAGER_IFACE = 'org.bluez.LEAdvertisingManager1'`
  docstring・直前のコメントはありません。
- `LE_ADV_IFACE` (定数) — `LE_ADV_IFACE = 'org.bluez.LEAdvertisement1'`
  docstring・直前のコメントはありません。
- `ADAPTER_IFACE` (定数) — `ADAPTER_IFACE = 'org.bluez.Adapter1'`
  docstring・直前のコメントはありません。
- `DEVICE_IFACE` (定数) — `DEVICE_IFACE = 'org.bluez.Device1'`
  docstring・直前のコメントはありません。
- `SERVICE_UUID` (定数) — `SERVICE_UUID = '7fdd3d1c-38ea-46cf-8b46-314ecf5f240c'`
  docstring・直前のコメントはありません。
- `RX_UUID` (定数) — `RX_UUID = '4d593029-28a2-4a6e-a1f0-3c2d5e8f9b01'`
  docstring・直前のコメントはありません。
- `TX_UUID` (定数) — `TX_UUID = 'd75dc4ca-7b2b-4e9c-8f0a-1d2e3f4a5b6c'`
  docstring・直前のコメントはありません。
- `PAIRED_FLAG_COMPANY_ID` (定数) — `PAIRED_FLAG_COMPANY_ID = 65535`
  Manufacturer data the apps read as the device's paired flag. 0xFFFF is the
  unassigned company id; the value is informational, not authenticated.
- `APP_PATH` (定数) — `APP_PATH = '/org/musegadget/app0'`
  docstring・直前のコメントはありません。
- `ADV_PATH` (定数) — `ADV_PATH = '/org/musegadget/advertisement0'`
  docstring・直前のコメントはありません。
- `Advertisement` (クラス) — `class Advertisement(dbus.service.Object)`
  docstring・直前のコメントはありません。
- `Application` (クラス) — `class Application(dbus.service.Object)`
  docstring・直前のコメントはありません。
- `Service` (クラス) — `class Service(dbus.service.Object)`
  docstring・直前のコメントはありません。
- `Characteristic` (クラス) — `class Characteristic(dbus.service.Object)`
  docstring・直前のコメントはありません。
- `BleServer` (クラス) — `class BleServer`
  Owns the adapter while setup is open; implements the setup Transport.

<!-- /item: musegadget__ble_server -->

## musegadget.ble_setup

<!-- source: linux/src/musegadget/ble_setup.py -->
<!-- item: musegadget__ble_setup -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.ble_setup`

### 説明

BLE setup commands: the protocol logic behind the GATT characteristics.

Independent of BlueZ: a transport delivers reassembled writes and sends
framed notifications. Messages are handled one at a time on a worker thread,
in arrival order, and every send happens under one lock so encrypted record
counters reach the phone in order.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `SENSITIVE_ACTIONS` (定数) — `SENSITIVE_ACTIONS = frozenset({'provision', 'provision_v2', 'wifi_scan', 'ota', 'device.ota', 'unpair', 'set_wifi', 'set_auth'})`
  docstring・直前のコメントはありません。
- `PLAINTEXT_STATUSES` (定数) — `PLAINTEXT_STATUSES = frozenset({'error_encryption_required', 'error_pairing_invalid_hello', 'error_pairing_unavailable', 'error_pairing_decrypt'})`
  docstring・直前のコメントはありません。
- `DISCONNECT_AFTER_ERROR_S` (定数) — `DISCONNECT_AFTER_ERROR_S = 0.3`
  docstring・直前のコメントはありません。
- `Transport` (クラス) — `class Transport(Protocol)`
  docstring・直前のコメントはありません。
- `Network` (クラス) — `class Network(Protocol)`
  docstring・直前のコメントはありません。
- `Credentials` (クラス) — `class Credentials`
  docstring・直前のコメントはありません。
- `VM_ID_MAX` (定数) — `VM_ID_MAX = 64`
  docstring・直前のコメントはありません。
- `preferred_vm` (関数) — `preferred_vmvalue: object -> str`
  provision_v2's ``preferred_vm_id`` when it is a VM id, else "".

  A VM id is 1 to 64 printable ASCII characters with no spaces, as on the
  ESP32. It is only a hint, so anything else is dropped rather than refusing
  the setup.
- `ProvisionFailed` (クラス) — `class ProvisionFailed(Exception)`
  Setup could not finish; ``status`` is what the app is told.
- `SetupController` (クラス) — `class SetupController`
  Handles one BLE setup client at a time.

  ``provision`` runs on its own thread with the saved credentials. It must
  verify them and persist them through ``commit`` (which runs under the
  pairing lock), raising :class:`ProvisionFailed` on failure.

<!-- /item: musegadget__ble_setup -->

## musegadget.cli

<!-- source: linux/src/musegadget/cli.py -->
<!-- item: musegadget__cli -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.cli`

### 説明

``musegadget`` command line.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger('musegadget')`
  docstring・直前のコメントはありません。
- `EXIT_TRUST_STORE` (定数) — `EXIT_TRUST_STORE = 78`
  EX_CONFIG: the trust store needs fixing first, so the systemd unit doesn't restart on it.
- `WAKE_SPEECH_TIMEOUT` (定数) — `WAKE_SPEECH_TIMEOUT = 5.0`
  Seconds a call started by a wake word waits for the caller to speak.
- `cmd_pair` (関数) — `cmd_pairargs: argparse.Namespace -> int`
  docstring・直前のコメントはありません。
- `cmd_run` (関数) — `cmd_runargs: argparse.Namespace -> int`
  docstring・直前のコメントはありません。
- `cmd_chat` (関数) — `cmd_chatargs: argparse.Namespace -> int`
  docstring・直前のコメントはありません。
- `cmd_send_user_msg` (関数) — `cmd_send_user_msgargs: argparse.Namespace -> int`
  docstring・直前のコメントはありません。
- `cmd_voice_call` (関数) — `cmd_voice_callargs: argparse.Namespace -> int`
  docstring・直前のコメントはありません。
- `cmd_info` (関数) — `cmd_infoargs: argparse.Namespace -> int`
  docstring・直前のコメントはありません。
- `cmd_unpair` (関数) — `cmd_unpairargs: argparse.Namespace -> int`
  docstring・直前のコメントはありません。
- `cmd_doctor` (関数) — `cmd_doctorargs: argparse.Namespace -> int`
  docstring・直前のコメントはありません。
- `main` (関数) — `mainargv: list[str] | None=None -> int`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__cli -->

## musegadget.commands

<!-- source: linux/src/musegadget/commands.py -->
<!-- item: musegadget__commands -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.commands`

### 説明

Commands the device's owner adds without changing this package.

Each ``<name>.json`` in the commands directory declares one command, named
after the file. ``pump.set.json``::

    {
      "description": "Switch the garden pump on or off.",
      "exec": ["/usr/local/bin/pump"],
      "required": {"on": {"type": "boolean", "description": "true for on."}},
      "timeout_ms": 10000
    }

``description``, ``required`` and ``optional`` are registered with the Muse
as they are, like the built-in ``COMMAND_SPECS``. When the Muse invokes the
command, ``exec`` runs as the run-as account, the way ``system.run`` does,
with no shell. Its declared parameters arrive as one JSON object on stdin. A
JSON object on stdout becomes the result; any other output is returned as
``{"output": ...}``. A non-zero exit, or running past ``timeout_ms``
(default 30 seconds), is an error.

The directory is read once, when the service starts. A file with a problem is
logged and skipped; it never stops the service.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `DEFAULT_TIMEOUT_MS` (定数) — `DEFAULT_TIMEOUT_MS = 30000`
  docstring・直前のコメントはありません。
- `MAX_TIMEOUT_MS` (定数) — `MAX_TIMEOUT_MS = 600000`
  docstring・直前のコメントはありません。
- `TIMEOUT_GRACE_MS` (定数) — `TIMEOUT_GRACE_MS = 5000`
  The Muse waits this much longer than the command may run, so a timeout
  reaches it as an error rather than as a lost invoke.
- `MAX_FILE_BYTES` (定数) — `MAX_FILE_BYTES = 64 * 1024`
  docstring・直前のコメントはありません。
- `MAX_NAME_LEN` (定数) — `MAX_NAME_LEN = 64`
  docstring・直前のコメントはありません。
- `RESERVED_PREFIXES` (定数) — `RESERVED_PREFIXES = ('system.', 'file.', 'device.', 'link.')`
  docstring・直前のコメントはありません。
- `PARAM_TYPES` (定数) — `PARAM_TYPES = {'string': (str,), 'integer': (int,), 'number': (int, float), 'boolean': (bool,), 'object': (dict,), 'array': (list,)}`
  docstring・直前のコメントはありません。
- `InvalidCommand` (クラス) — `class InvalidCommand(Exception)`
  docstring・直前のコメントはありません。
- `DropInCommand` (クラス) — `class DropInCommand`
  docstring・直前のコメントはありません。
- `parse` (関数) — `parsename: str, data: dict -> DropInCommand`
  Validate one command file's contents. Raises InvalidCommand.
- `load` (関数) — `loaddirectory: Path -> list`
  The valid commands in ``directory``, sorted by name.

  A missing directory has none. Problems with a file are logged, and the
  file is skipped.

<!-- /item: musegadget__commands -->

## musegadget.config

<!-- source: linux/src/musegadget/config.py -->
<!-- item: musegadget__config -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.config`

### 説明

Persistent device state: identity and pairing credentials.

### 公開シンボル

- `STATE_DIR_ENV` (定数) — `STATE_DIR_ENV = 'MUSEGADGET_STATE_DIR'`
  docstring・直前のコメントはありません。
- `SOCKET_ENV` (定数) — `SOCKET_ENV = 'MUSEGADGET_SOCKET'`
  docstring・直前のコメントはありません。
- `DEFAULT_SOCKET` (定数) — `DEFAULT_SOCKET = Path('/run/musegadget/musegadget.sock')`
  docstring・直前のコメントはありません。
- `DEFAULT_STATE_DIR` (定数) — `DEFAULT_STATE_DIR = Path('/var/lib/musegadget')`
  docstring・直前のコメントはありません。
- `IDENTITY_FILE` (定数) — `IDENTITY_FILE = 'identity.json'`
  docstring・直前のコメントはありません。
- `PAIRING_FILE` (定数) — `PAIRING_FILE = 'pairing.json'`
  docstring・直前のコメントはありません。
- `SDK_TOKEN_ENV` (定数) — `SDK_TOKEN_ENV = 'MUSEGADGET_SDK_TOKEN'`
  docstring・直前のコメントはありません。
- `SDK_TOKEN_FILE` (定数) — `SDK_TOKEN_FILE = 'sdk_token'`
  docstring・直前のコメントはありません。
- `ERROR_REPORT_FILE` (定数) — `ERROR_REPORT_FILE = 'error_report.json'`
  docstring・直前のコメントはありません。
- `OWNER_LOCK_FILE` (定数) — `OWNER_LOCK_FILE = '.owner.lock'`
  docstring・直前のコメントはありません。
- `OWNED_MARK_FILE` (定数) — `OWNED_MARK_FILE = '.musegadget-state'`
  Written when this package makes the state directory: unpairing sweeps only a directory that's the default one or
  carries it, never one MUSEGADGET_STATE_DIR points at that holds other things.
- `KEEP_FILES` (定数) — `KEEP_FILES = (IDENTITY_FILE, SDK_TOKEN_FILE, ERROR_REPORT_FILE, OWNER_LOCK_FILE, OWNED_MARK_FILE, 'guard-ledger.jsonl')`
  What unpairing keeps in the state directory: the device's identity, its maker's SDK token, the file of the run
  record error_report.py keeps while the service runs (what's in it goes with the owner), the lock that
  orders pairing and unpairing (owner_lock()), and the command guard example's ledger where its earlier versions kept
  it: an administrator's audit record of the commands Muse ran, kept on purpose across owners (archive or remove it
  when the device changes hands). Everything else there is the owner's and goes (forget_owner()), so a file added
  later goes too.
- `CUSTOM_SERVER_HOSTS_ENV` (定数) — `CUSTOM_SERVER_HOSTS_ENV = 'MUSEGADGET_CUSTOM_SERVER_HOSTS'`
  "1": pairing and the saved pairing take any server host (server_hosts.py).
  Off by default; turn it on only for development.
- `COMMANDS_DIR_ENV` (定数) — `COMMANDS_DIR_ENV = 'MUSEGADGET_COMMANDS_DIR'`
  docstring・直前のコメントはありません。
- `DEFAULT_COMMANDS_DIR` (定数) — `DEFAULT_COMMANDS_DIR = Path('/etc/musegadget/commands.d')`
  docstring・直前のコメントはありません。
- `NODE_ID_RE` (定数) — `NODE_ID_RE = re.compile('[a-z]+-[0-9a-f]{6}')`
  A node id as a pairing stores it (identity.py).
- `NO_NODE_ID` (定数) — `NO_NODE_ID = 'Saved pairing has no node id (it was made by an earlier version).'`
  docstring・直前のコメントはありません。
- `custom_server_hosts` (関数) — `custom_server_hosts -> bool`
  Whether any server host is accepted (CUSTOM_SERVER_HOSTS_ENV), for development.
- `state_dir` (関数) — `state_dir -> Path`
  docstring・直前のコメントはありません。
- `socket_path` (関数) — `socket_path -> Path`
  Local socket where programs on this device hand messages to the service.
- `commands_dir` (関数) — `commands_dir -> Path`
  Where the device's owner adds commands (see ``musegadget.commands``).
- `sdk_token` (関数) — `sdk_tokendirectory: Path | None=None -> str | None`
  The SDK token from $MUSEGADGET_SDK_TOKEN or the state dir, if any.

  Raises ValueError for a token that gadgets.muse.ai could not have issued.
- `sdk_token_hint` (関数) — `sdk_token_hinttoken: str | None -> str`
  The part of an SDK token gadgets.muse.ai shows, or "none" without a token.
  Kept in the root-only pairing file to tell which token pairing used; never
  printed or logged (sdk_token_fingerprint is what output shows).
- `sdk_token_fingerprint` (関数) — `sdk_token_fingerprinttoken: str | None -> str`
  What output may show of an SDK token: "none", or its length and a SHA-256
  prefix ("48 chars, sha256 1a2b3c4d"), never any of its characters (as the
  ESP32 firmware logs it).
- `load_json` (関数) — `load_jsonname: str, directory: Path | None=None -> dict | None`
  docstring・直前のコメントはありません。
- `pairing_problem` (関数) — `pairing_problemsaved: object -> str | None`
  Describe an invalid saved pairing without including credential values.
- `save_json` (関数) — `save_jsonname: str, data: dict, directory: Path | None=None -> None`
  Atomically write ``data``, readable only by the owner.

  A crash leaves either the old file or the new one, never a partial file.
- `owner_lock` (関数) — `owner_lockdirectory: Path | None=None`
  Held while a pairing is saved or its owner forgotten, by every process: one never runs inside the other.
- `forget_owner` (関数) — `forget_ownerdirectory: Path | None=None, *, pairing: dict | None=None -> bool`
  Unpair: remove everything in the state directory but KEEP_FILES, the pairing and whatever else the owner left.

  `pairing`: only the owner of that one; paired again meanwhile, the new owner's state stays (False). The pairing
  goes last: cut short, the device is still paired, so the next unpair (the user's, or the Muse's when the device
  connects) finishes it. A directory this package didn't make (a MUSEGADGET_STATE_DIR pointed at another) gives up
  only the pairing.
- `pairing_is` (関数) — `pairing_isowner: object -> bool`
  Whether the pairing saved now is still that owner's (pairing_owner()): what anything acting for an owner (a
  session's sends and commands, a voice call's audio) asks at the moment it acts. Can't tell: as if gone.
- `pairing_owner` (関数) — `pairing_ownerpairing: object -> object`
  What names a pairing's owner whatever its tokens: the id save_pairing() gave it, or, for one saved before
  pairings had ids, one its refresh token names (a hash, never the token). A token rotation keeps it: the service
  writes it into the rotated pairing as its id. None: not paired.
- `save_pairing` (関数) — `save_pairingrecord: dict, directory: Path | None=None -> None`
  A new pairing, first or forced over another: it starts from the device's files alone (KEEP_FILES), as an
  unpair leaves them, so nothing an earlier owner or a hand-set gadget left reaches the new owner.

  The new pairing is written first beside the old one, so a write that fails leaves the old pairing and its files;
  then the earlier owner's files go, then it takes the old one's place in one step (a step that fails drops both
  pairings, as an unpair would, rather than leave the old one without its files). Cut short after the files went,
  the device is still paired to the old owner, with nothing of theirs left; the next pairing or unpair replaces or
  drops what was written. A running service sees the change (pairing_owner()) and moves to it.
- `delete_json` (関数) — `delete_jsonname: str, directory: Path | None=None -> None`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__config -->

## musegadget.device_guide

<!-- source: linux/src/musegadget/device_guide.py -->
<!-- item: musegadget__device_guide -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.device_guide`

### 説明

``device.guide``: the device's usage guide, in Markdown.

### 公開シンボル

- `COMMAND` (定数) — `COMMAND = 'device.guide'`
  docstring・直前のコメントはありません。
- `MAX_BYTES` (定数) — `MAX_BYTES = 4096`
  docstring・直前のコメントはありません。
- `SPEC` (定数) — `SPEC = {'description': "This device's usage guide (Markdown): what it is, its controls and limits.", 'required': {}, 'optional': {}}`
  docstring・直前のコメントはありません。
- `default_guide` (関数) — `default_guide -> str`
  The Linux client's own guide, from ``data/guide.md`` without its license header.
- `check` (関数) — `checkguide: str -> str`
  ``guide``, or ``ValueError`` if it is empty or over ``MAX_BYTES`` of UTF-8.
- `payload` (関数) — `payloadguide: str -> dict`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__device_guide -->

## musegadget.doctor

<!-- source: linux/src/musegadget/doctor.py -->
<!-- item: musegadget__doctor -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.doctor`

### 説明

Read-only local diagnostics; never pair, rotate tokens, or start services.

### 公開シンボル

- `CheckResult` (クラス) — `class CheckResult(TypedDict)`
  docstring・直前のコメントはありません。
- `check_pairing` (関数) — `check_pairingdirectory: Path -> CheckResult`
  Check saved credential structure without displaying or validating secrets online.
- `check_sdk_token` (関数) — `check_sdk_tokendirectory: Path -> CheckResult`
  Reuse SDK token validation, checking file access before its optional-file reader.
- `OPENRC_SOFTLEVEL` (定数) — `OPENRC_SOFTLEVEL = Path('/run/openrc/softlevel')`
  OpenRC keeps this file while it runs the system; the installer checks it too.
- `DINIT_SOCKET` (定数) — `DINIT_SOCKET = Path('/run/dinitctl')`
  dinit's control socket, present while the system instance runs; the
  installer checks for it too.
- `check_service` (関数) — `check_service -> CheckResult`
  Inspect the installed service without starting or restarting it.
- `check_openrc_service` (関数) — `check_openrc_service -> CheckResult`
  Inspect the installed OpenRC service without starting or restarting it.
- `check_dinit_service` (関数) — `check_dinit_service -> CheckResult`
  Inspect the installed dinit service without starting or restarting it.
- `check_bluetooth` (関数) — `check_bluetooth -> CheckResult`
  Check BlueZ's default controller; Bluetooth is needed for pairing, not normal operation.
- `check_network` (関数) — `check_network -> CheckResult`
  Use the setup TCP probe; this does not test TLS, credentials, or a VM session.
- `check_trust_store` (関数) — `check_trust_store -> CheckResult`
  Check the system trust store, which musegadget won't use while it holds a compromised root.
- `run_checks` (関数) — `run_checks -> tuple[CheckResult, ...]`
  Collect independent checks, leaving device files and services unchanged.
- `format_check` (関数) — `format_checkresult: CheckResult -> str`
  Render one check using only diagnostic details, never raw command output or tokens.

<!-- /item: musegadget__doctor -->

## musegadget.error_report

<!-- source: linux/src/musegadget/error_report.py -->
<!-- item: musegadget__error_report -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.error_report`

### 説明

Tell the Muse, once, that the previous run of the service crashed.

``watch_run`` wraps the service's whole run and keeps a small record in the
state directory. A run that ends in an exception, or that vanishes while the
machine stays up (killed, out of memory), leaves the record behind; the next
run turns it into one ``link.error_report`` message (protocols/ERROR_REPORT.md)
and the service sends it after it registers.

The report names the exception's type and where it was raised (file name, line
and function). It never carries the exception's message, a path, a log line or
anything else that could name the device, its network or its owner.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `RECORD_FILE` (定数) — `RECORD_FILE = config.ERROR_REPORT_FILE`
  docstring・直前のコメントはありません。
- `ENABLE_ENV` (定数) — `ENABLE_ENV = 'MUSEGADGET_ERROR_REPORT'`
  "0" turns crash reports off: nothing is recorded and nothing is sent.
- `SCHEMA_VERSION` (定数) — `SCHEMA_VERSION = 1`
  docstring・直前のコメントはありません。
- `MAX_VERSION_CHARS` (定数) — `MAX_VERSION_CHARS = 31`
  docstring・直前のコメントはありません。
- `MAX_CAUSE_CHARS` (定数) — `MAX_CAUSE_CHARS = 47`
  docstring・直前のコメントはありません。
- `MAX_DETAIL_CHARS` (定数) — `MAX_DETAIL_CHARS = 95`
  docstring・直前のコメントはありません。
- `enabled` (関数) — `enabled -> bool`
  docstring・直前のコメントはありません。
- `watch_run` (関数) — `watch_runversion: str, directory: Path | None=None -> Iterator[None]`
  Wrap the service's run: an exception that escapes it is a crash.

  Stopping on a signal, ``KeyboardInterrupt`` and ``SystemExit`` are clean
  exits.
- `pending_message` (関数) — `pending_messagedirectory: Path | None=None -> dict | None`
  The ``link.error_report`` message waiting to be sent, if any.
- `mark_sent` (関数) — `mark_sentdirectory: Path | None=None -> None`
  docstring・直前のコメントはありません。
- `run_alive` (関数) — `run_aliverun: object -> bool`
  Whether the service that wrote this run record is still running: no fault recorded (one that escaped ends it),
  this boot's, its pid alive.

<!-- /item: musegadget__error_report -->

## musegadget.executor

<!-- source: linux/src/musegadget/executor.py -->
<!-- item: musegadget__executor -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.executor`

### 説明

The commands a Muse can invoke on this device.

Shell commands, file operations and the owner's drop-in commands
(``musegadget.commands``) run in child processes as a separate,
unprivileged account (``run_as``), never as the service account, which owns
the device credentials. A command gets exactly the access that account has.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `DEFAULT_TIMEOUT_S` (定数) — `DEFAULT_TIMEOUT_S = 120`
  docstring・直前のコメントはありません。
- `MAX_TIMEOUT_S` (定数) — `MAX_TIMEOUT_S = 600`
  docstring・直前のコメントはありません。
- `KILL_GRACE_S` (定数) — `KILL_GRACE_S = 2`
  How long to wait for output after killing a timed-out command's process group.
- `DRAIN_S` (定数) — `DRAIN_S = 0.5`
  Bound draining after the direct child exits, even if descendants hold its pipes.
- `READ_SLICE_S` (定数) — `READ_SLICE_S = 0.01`
  Give all three pipes a turn, even if one output stream stays readable.
- `MAX_OUTPUT_BYTES` (定数) — `MAX_OUTPUT_BYTES = 96 * 1024`
  The control stream accepts at most 256 KiB per message from the device; leave
  room for the JSON envelope and escaping.
- `SAFE_PATH` (定数) — `SAFE_PATH = '/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin'`
  docstring・直前のコメントはありません。
- `COMMAND_SPECS` (定数) — `COMMAND_SPECS = {'system.run': {'description': 'Run a shell command on this Linux device with bash and return its stdout, stderr and exit code. Output over 96 KiB per stream...`
  docstring・直前のコメントはありません。
- `Account` (クラス) — `class Account`
  docstring・直前のコメントはありません。
- `ok` (関数) — `okpayload: dict -> dict`
  docstring・直前のコメントはありません。
- `error` (関数) — `errormessage: str -> dict`
  docstring・直前のコメントはありません。
- `Executor` (クラス) — `class Executor`
  docstring・直前のコメントはありません。
- `device_health` (関数) — `device_health -> dict`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__executor -->

## musegadget.fileops

<!-- source: linux/src/musegadget/fileops.py -->
<!-- item: musegadget__fileops -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.fileops`

### 説明

File reads and chunked writes, run as the command account.

Invoked as ``python -m musegadget.fileops`` in a child process started as the
account that runs commands, so file access is limited by that account's
permissions rather than the service's. Takes a JSON request on stdin and
prints a JSON result.

Writes land in a hidden partial file next to the target and publish it
atomically once the final chunk arrives and its SHA-256 matches. Without
overwrite, publication refuses any existing destination directory entry; on a
filesystem without hard links, see ``_publish_without_link`` for the limit.

### 公開シンボル

- `MAX_CHUNK_BYTES` (定数) — `MAX_CHUNK_BYTES = 64 * 1024`
  docstring・直前のコメントはありません。
- `FileOpError` (クラス) — `class FileOpError(Exception)`
  docstring・直前のコメントはありません。
- `read` (関数) — `readrequest: dict -> dict`
  docstring・直前のコメントはありません。
- `write` (関数) — `writerequest: dict -> dict`
  docstring・直前のコメントはありません。
- `OPERATIONS` (定数) — `OPERATIONS = {'read': read, 'write': write}`
  docstring・直前のコメントはありません。
- `main` (関数) — `main -> int`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__fileops -->

## musegadget.identity

<!-- source: linux/src/musegadget/identity.py -->
<!-- item: musegadget__identity -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.identity`

### 説明

Stable device identity.

The identity is a random, locally administered MAC-shaped value generated
once and kept across upgrades and unpairing. It is not read from a network
interface, so it works on machines without Wi-Fi and never exposes a real
hardware address. The derived names follow the Muse Gadget conventions the
apps expect: the node id and the BLE name end in the same six hex digits.

Node ids: a new pairing offers ``gadget-xxxxxx`` and stores it with the device
tokens, which are issued for it. The stored id is the one in use until the
device is paired again. A stored id is never renamed. A pairing made before
ids were stored names none and isn't used (``config.pairing_problem()``): pair
again.

### 公開シンボル

- `NODE_ID_PREFIX` (定数) — `NODE_ID_PREFIX = 'gadget-'`
  docstring・直前のコメントはありません。
- `BLE_NAME_PREFIX` (定数) — `BLE_NAME_PREFIX = 'MuseGadget'`
  docstring・直前のコメントはありません。
- `Identity` (クラス) — `class Identity`
  docstring・直前のコメントはありません。
- `generate_mac` (関数) — `generate_macrandom_bytes: Callable[[int], bytes]=os.urandom -> str`
  docstring・直前のコメントはありません。
- `load_or_create` (関数) — `load_or_createdirectory: Path | None=None, random_bytes: Callable[[int], bytes]=os.urandom -> Identity`
  The device's identity, with the node id of its current pairing, if any.

<!-- /item: musegadget__identity -->

## musegadget.link_client

<!-- source: linux/src/musegadget/link_client.py -->
<!-- item: musegadget__link_client -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.link_client`

### 説明

One control session with a Muse VM.

Opens a WebSocket to ``/v1/noise`` with the per-VM bearer in an Authorization
header, runs the Noise XX handshake, then opens a long-lived ``POST
/api/gadget/control`` stream on the VM's Gadget API service. Both directions
of that stream carry JSON messages, each prefixed with its length as a
little-endian u32:

* device → VM: ``link.register`` (capabilities), then ``link.result`` for
  each invoke;
* VM → device: the register reply, ``link.invoke`` requests, and events such
  as ``link.unpaired``.

Messages the device sends to the Muse (:meth:`LinkSession.send_chat`) go as
separate ``POST /chat/stream`` requests on the same session, to the VM's
daemon like every request other than the control stream.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `NOISE_PATH` (定数) — `NOISE_PATH = '/v1/noise'`
  docstring・直前のコメントはありません。
- `CONTROL_PATH` (定数) — `CONTROL_PATH = '/api/gadget/control'`
  docstring・直前のコメントはありません。
- `CONTROL_SERVICE` (定数) — `CONTROL_SERVICE = 'gadget'`
  docstring・直前のコメントはありません。
- `CHAT_PATH` (定数) — `CHAT_PATH = '/chat/stream'`
  docstring・直前のコメントはありません。
- `GADGET_ME_PATH` (定数) — `GADGET_ME_PATH = '/api/gadget/me'`
  The Gadget API's discovery call, which carries the Muse's name.
- `APP_ID` (定数) — `APP_ID = 'musegadget'`
  docstring・直前のコメントはありません。
- `REQUEST_TIMEOUT_S` (定数) — `REQUEST_TIMEOUT_S = 60`
  docstring・直前のコメントはありません。
- `MAX_RESPONSE_BYTES` (定数) — `MAX_RESPONSE_BYTES = 1024 * 1024`
  docstring・直前のコメントはありません。
- `HANDSHAKE_TIMEOUT_S` (定数) — `HANDSHAKE_TIMEOUT_S = 20`
  docstring・直前のコメントはありません。
- `PING_INTERVAL_S` (定数) — `PING_INTERVAL_S = 20`
  docstring・直前のコメントはありません。
- `MAX_CONCURRENT_INVOKES` (定数) — `MAX_CONCURRENT_INVOKES = 4`
  docstring・直前のコメントはありません。
- `MAX_INBOUND_MESSAGE` (定数) — `MAX_INBOUND_MESSAGE = 4 * 1024 * 1024`
  docstring・直前のコメントはありません。
- `RECEIVE_FRAMES_PER_TURN` (定数) — `RECEIVE_FRAMES_PER_TURN = 32`
  docstring・直前のコメントはありません。
- `RECEIVE_BYTES_PER_TURN` (定数) — `RECEIVE_BYTES_PER_TURN = 64 * 1024`
  docstring・直前のコメントはありません。
- `MAX_CONTROL_MESSAGE_BYTES` (定数) — `MAX_CONTROL_MESSAGE_BYTES = 256 * 1024`
  Documented VM limit: 256 KiB per device control message. Include the u32
  length prefix in our budget, conservatively, not just the JSON payload.
- `REGISTER_ID_BYTES` (定数) — `REGISTER_ID_BYTES = 36`
  docstring・直前のコメントはありません。
- `MAX_CHAT_EVENT_BYTES` (定数) — `MAX_CHAT_EVENT_BYTES = 256 * 1024`
  docstring・直前のコメントはありません。
- `MAX_STREAM_BUFFER_BYTES` (定数) — `MAX_STREAM_BUFFER_BYTES = 1024 * 1024`
  docstring・直前のコメントはありません。
- `MAX_TTS_BUFFER_BYTES` (定数) — `MAX_TTS_BUFFER_BYTES = 8 * 1024 * 1024`
  docstring・直前のコメントはありません。
- `STREAM_CHUNK_BYTES` (定数) — `STREAM_CHUNK_BYTES = 16 * 1024`
  docstring・直前のコメントはありません。
- `MAX_VOICE_BYTES` (定数) — `MAX_VOICE_BYTES = 2 * 1024 * 1024`
  docstring・直前のコメントはありません。
- `MAX_IMAGE_BYTES` (定数) — `MAX_IMAGE_BYTES = 2 * 1024 * 1024`
  docstring・直前のコメントはありません。
- `IMAGE_MIME_TYPES` (定数) — `IMAGE_MIME_TYPES = ('image/jpeg', 'image/png', 'image/gif', 'image/webp')`
  docstring・直前のコメントはありません。
- `REQUEST_CHUNK_BYTES` (定数) — `REQUEST_CHUNK_BYTES = 16 * 1024`
  docstring・直前のコメントはありません。
- `MAX_INLINE_REQUEST_BYTES` (定数) — `MAX_INLINE_REQUEST_BYTES = 64 * 1024`
  docstring・直前のコメントはありません。
- `DEFAULT_MODEL_ID` (定数) — `DEFAULT_MODEL_ID = 'muse-gadget-linux'`
  docstring・直前のコメントはありません。
- `DEFAULT_MODEL_NAME` (定数) — `DEFAULT_MODEL_NAME = 'Linux gadget'`
  docstring・直前のコメントはありません。
- `MAX_MODEL_NAME_BYTES` (定数) — `MAX_MODEL_NAME_BYTES = 128`
  docstring・直前のコメントはありません。
- `check_model` (関数) — `check_modelmodel_id: str, model_name: str, guide: str | None -> None`
  Raise ValueError for a model id, name or guide outside protocols/DEVICE.md's rules.
- `Outcome` (クラス) — `class Outcome(enum.Enum)`
  docstring・直前のコメントはありません。
- `DeviceDescription` (クラス) — `class DeviceDescription`
  docstring・直前のコメントはありません。
- `encode_message` (関数) — `encode_messageobj: dict -> bytes`
  docstring・直前のコメントはありません。
- `MessageDecoder` (クラス) — `class MessageDecoder`
  Splits the control stream into length-prefixed JSON messages.

  A message may span body chunks, so bytes are buffered until complete.
- `validate_app_id` (関数) — `validate_app_idapp_id: str -> str`
  Voice app identity is fixed for the entire Noise connection.
- `noise_url` (関数) — `noise_urlnoise_host: str, vm_id: str, app_id: str | None=None -> str`
  docstring・直前のコメントはありません。
- `SideChat` (クラス) — `class SideChat`
  docstring・直前のコメントはありません。
- `check_image` (関数) — `check_imageimage_bytes: bytes, mime_type: str -> None`
  Raise ``ValueError`` unless ``LinkSession.send_image`` takes this picture.
- `LinkSession` (クラス) — `class LinkSession`
  docstring・直前のコメントはありません。
- `printable` (関数) — `printabletext: str -> str`
  text with control characters replaced, so it can't forge log lines.
- `describe_result` (関数) — `describe_resultresult: dict -> str`
  How an invoke ended, for the log. Never its parameters, output or error,
  which can echo them.
- `HttpStreamError` (クラス) — `class HttpStreamError(ConnectionError)`
  Muse refused an HTTP request carried by the Noise session.
- `RequestRejected` (クラス) — `class RequestRejected(ConnectionError)`
  Muse refused a ``send_chat``, ``send_voice`` or ``send_image`` request.
- `acknowledgement` (関数) — `acknowledgementresult: dict -> dict`
  Muse's acknowledgement in a ``send_chat``, ``send_voice`` or ``send_image`` result.

  Raises :class:`RequestRejected` when Muse refused the request, and
  ``ValueError`` when it accepted it without an acknowledgement.
- `HttpStream` (クラス) — `class HttpStream`
  Response headers and bounded byte chunks dispatched by the reader.

<!-- /item: musegadget__link_client -->

## musegadget.muse_api

<!-- source: linux/src/musegadget/muse_api.py -->
<!-- item: musegadget__muse_api -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.muse_api`

### 説明

Client for the Muse device API: leased VM lookup.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `API_BASE` (定数) — `API_BASE = 'https://api.muse.ai'`
  docstring・直前のコメントはありません。
- `FETCH_PATH` (定数) — `FETCH_PATH = '/fetch_vms'`
  docstring・直前のコメントはありません。
- `REFRESH_PATH` (定数) — `REFRESH_PATH = '/device_token/refresh'`
  docstring・直前のコメントはありません。
- `FETCH_TIMEOUT_S` (定数) — `FETCH_TIMEOUT_S = 15`
  docstring・直前のコメントはありません。
- `MAX_REDIRECTS` (定数) — `MAX_REDIRECTS = 5`
  docstring・直前のコメントはありません。
- `api_root` (関数) — `api_rootapi_url_v2: str='' -> str`
  The URL that API paths are appended to: ``api_url_v2``, or the Muse API.

  ``api_url`` is ignored. Only older firmware reads it, adding ``/hatch``.
  A base this client doesn't allow (``server_hosts``) gives the Muse API.
- `same_origin` (関数) — `same_originurl: str, target: str -> bool`
  True when ``target`` has ``url``'s scheme, host and port.

  Every request that carries a token follows a redirect only this far, as
  the ESP32 does (``vm_api.c``): never to another host or port, nor from
  https to http.
- `user_agent` (関数) — `user_agent -> str`
  docstring・直前のコメントはありません。
- `vm_session_id` (関数) — `vm_session_idvm: dict -> str`
  The VM id a session names for this fetch_vms entry: its vm_id, else the first host label of its vm_url
  (wss://<id>.<domain>/: letters, digits and dashes only), as the ESP32 derives it (esp32/main/vm_connect.h). A
  VM's name is never an id. "": none to take, so no session can name it.
- `fetch_vms_with_status` (関数) — `fetch_vms_with_statusaccess_token: str, root: str=api_root() -> tuple[list[dict], int | None]`
  Leased VMs for the device token, plus the HTTP status if one arrived.

  Returns ``(vms, status)``; ``status`` is ``None`` when no HTTP response
  was obtained. A 401 means the device token was rejected, which a retry
  won't fix; a ``None`` status is a transport failure worth retrying.
- `refresh_device_token` (関数) — `refresh_device_tokenrefresh_token: str, device_id: str, root: str=api_root(), sdk_token: str | None=None -> tuple[dict | None, int | None]`
  Rotate the device token pair with the refresh token.

  Returns ``(tokens, status)``: ``tokens`` is None on failure, and
  ``status`` is the HTTP status that ended the attempt, or None for a
  transport failure. A 401 means the pairing is gone and the device must be
  paired again.

  The access token is never presented, as on the ESP32: the server can
  accept it and answer 200 with replacement tokens that every endpoint then
  rejects, which would overwrite working credentials.

<!-- /item: musegadget__muse_api -->

## musegadget.muse_turn

<!-- source: linux/src/musegadget/muse_turn.py -->
<!-- item: musegadget__muse_turn -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.muse_turn`

### 説明

One request a gadget sends to Muse, followed through Muse's chat event stream.

Create a :class:`MuseTurn` before sending the request, feed it every event from
``LinkSession.subscribe_chat``, and acknowledge it with the ``send_chat`` or
``send_voice`` response. It returns typed events for this request only:

* :class:`AgentStatus` when Muse reports public progress on the request.
* :class:`Reply` each time one of Muse's answer messages changes.
* :class:`TaskFinished` when Muse reports the request's task terminal.

Events that arrive before the acknowledgement are held and returned by
:meth:`MuseTurn.acknowledge`. Events from other chats, other requests, and
earlier turns (see :class:`ReplayScope`) are dropped. :meth:`MuseTurn.complete`
says when Muse is done answering.

### 公開シンボル

- `REPLY_QUIET_S` (定数) — `REPLY_QUIET_S = 3.0`
  docstring・直前のコメントはありません。
- `DETAIL_REPLY_QUIET_S` (定数) — `DETAIL_REPLY_QUIET_S = 30.0`
  docstring・直前のコメントはありません。
- `EMPTY_REPLY_GRACE_S` (定数) — `EMPTY_REPLY_GRACE_S = 1.0`
  docstring・直前のコメントはありません。
- `AgentStatus` (クラス) — `class AgentStatus`
  Muse's public status for this request; either field is None when absent.

  ``activity_text`` has its control characters removed, except tab and newline.
- `Reply` (クラス) — `class Reply`
  One assistant message answering the request, as it stands after the latest event.

  ``text`` is the best current text: the streamed deltas, replaced by Muse's final
  text when it sends one. ``streamed`` is the deltas alone, in arrival order.
  ``bound`` is True once the message is proven to answer this request (it arrived
  on the gadget's own chat, or its parent chain reaches the request) rather than
  merely carrying no parent on a shared chat. Both texts have their control
  characters removed, except tab and newline.
- `TaskFinished` (クラス) — `class TaskFinished`
  Muse reported the request's task terminal.
- `TurnEvent` (定数) — `TurnEvent = Union[AgentStatus, Reply, TaskFinished]`
  docstring・直前のコメントはありません。
- `ReplayScope` (クラス) — `class ReplayScope`
  Chat IDs retired by earlier turns on one connection, bounded to ``limit`` entries.

  Share one scope across the turns of a gadget that owns its chat: events carrying
  a retired ID are replays and never reach a later turn.
- `transcript_text` (関数) — `transcript_textvalue, message_id: Optional[str]=None -> str`
  Read only assistant text content from Muse's structured transcript.
- `MuseTurn` (クラス) — `class MuseTurn`
  Muse's work on one request, bound to the request's acknowledged user message.

  ``session_id`` is the chat the request goes to; None learns it from the
  acknowledgement. ``owns_chat`` means the gadget owns that chat, so every event on
  it belongs to the current turn, and the acknowledgement must confirm the chat as
  a thread; ``replay_scope`` then filters replays of earlier turns. Assistant
  messages without a parent that first appear before ``ignore_parentless_until``
  (a ``time.monotonic()`` value) are ignored, for example answers to a stop request.

  Raises ValueError when Muse's events exceed this turn's size bounds.

  Read-only state:

  * ``acknowledged``: the request's user message is known, so events bind as they arrive.
  * ``busy``: Muse reports work in progress on the request.
  * ``task_finished``: Muse reported the request's task terminal, and no other task of it runs.
  * ``activity_code``: Muse's latest agent activity code, or ``"other"`` for an unknown code.
  * ``last_activity``: the ``time.monotonic()`` of the last event that changed this turn.

<!-- /item: musegadget__muse_turn -->

## musegadget.network

<!-- source: linux/src/musegadget/network.py -->
<!-- item: musegadget__network -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.network`

### 説明

Connectivity checks used during setup.

### 公開シンボル

- `CURRENT_CONNECTION_LABEL` (定数) — `CURRENT_CONNECTION_LABEL = 'Use current connection'`
  docstring・直前のコメントはありません。
- `api_proxy` (関数) — `api_proxy -> str | None`
  The proxy URL for HTTPS to the Muse API, or None to connect directly.

  The same rule urllib and websockets (15 and later) apply: ``https_proxy``
  from the environment, unless ``no_proxy`` covers the host. A URL without
  a scheme is an http:// one, as urllib reads it.
- `proxy_supported` (関数) — `proxy_supportedproxy: str -> bool`
  True for an http:// proxy, the only kind every connection here can use.
- `proxy_display` (関数) — `proxy_displayproxy: str -> str`
  The proxy URL without any user name or password, safe to print.
- `is_online` (関数) — `is_onlinetimeout: float=5.0 -> bool`
  True if the Muse API host is reachable on port 443.

  Through the proxy when one applies (see ``api_proxy``), since the API and
  the Muse connection go through it too; otherwise with a direct TCP
  connection.
- `active_wifi_ssid` (関数) — `active_wifi_ssid -> str | None`
  SSID of the active Wi-Fi connection, via NetworkManager or wpa_supplicant.
- `current_connection_entry` (関数) — `current_connection_entry -> dict`
  The single scan entry offered when the device is already online.

  It is marked open so the apps skip the password field. The device ignores
  whatever credentials come back. Using the real SSID lets the app preselect
  it when the phone is on the same network.

<!-- /item: musegadget__network -->

## musegadget.noise

<!-- source: linux/src/musegadget/noise/__init__.py -->
<!-- item: musegadget__noise -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.noise`

### 説明

Muse Noise protocol: Noise XX handshake, framing and service envelopes.

<!-- /item: musegadget__noise -->

## musegadget.noise._proto

<!-- source: linux/src/musegadget/noise/_proto.py -->
<!-- item: musegadget__noise___proto -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.noise._proto`

### 説明

この項目に、付随する説明コメントや docstring は出典ファイルにありません。定義そのものが意味の根拠です。

### 公開シンボル

- `WIRE_VARINT` (定数) — `WIRE_VARINT = 0`
  docstring・直前のコメントはありません。
- `WIRE_FIXED64` (定数) — `WIRE_FIXED64 = 1`
  docstring・直前のコメントはありません。
- `WIRE_DELIMITED` (定数) — `WIRE_DELIMITED = 2`
  docstring・直前のコメントはありません。
- `WIRE_FIXED32` (定数) — `WIRE_FIXED32 = 5`
  docstring・直前のコメントはありません。
- `MAX_FIELD_NUMBER` (定数) — `MAX_FIELD_NUMBER = (1 << 29) - 1`
  docstring・直前のコメントはありません。
- `FIRST_RESERVED_FIELD_NUMBER` (定数) — `FIRST_RESERVED_FIELD_NUMBER = 19000`
  docstring・直前のコメントはありません。
- `LAST_RESERVED_FIELD_NUMBER` (定数) — `LAST_RESERVED_FIELD_NUMBER = 19999`
  docstring・直前のコメントはありません。
- `ProtoError` (クラス) — `class ProtoError(ValueError)`
  Raised when a Muse Noise protobuf message is malformed.
- `encode_varint` (関数) — `encode_varintvalue: int -> bytes`
  docstring・直前のコメントはありません。
- `signed_int64_value` (関数) — `signed_int64_valuevalue: int -> int`
  docstring・直前のコメントはありません。
- `signed_int32_value` (関数) — `signed_int32_valuevalue: int -> int`
  docstring・直前のコメントはありません。
- `decode_int64` (関数) — `decode_int64value: int -> int`
  docstring・直前のコメントはありません。
- `decode_int32` (関数) — `decode_int32value: int -> int`
  docstring・直前のコメントはありません。
- `decode_uint32` (関数) — `decode_uint32value: int -> int`
  docstring・直前のコメントはありません。
- `encode_key` (関数) — `encode_keyfield_number: int, wire_type: int -> bytes`
  docstring・直前のコメントはありません。
- `varint_field` (関数) — `varint_fieldfield_number: int, value: int -> bytes`
  docstring・直前のコメントはありません。
- `int64_field` (関数) — `int64_fieldfield_number: int, value: int -> bytes`
  docstring・直前のコメントはありません。
- `int32_field` (関数) — `int32_fieldfield_number: int, value: int -> bytes`
  docstring・直前のコメントはありません。
- `uint32_field` (関数) — `uint32_fieldfield_number: int, value: int -> bytes`
  docstring・直前のコメントはありません。
- `bool_field` (関数) — `bool_fieldfield_number: int, value: bool -> bytes`
  docstring・直前のコメントはありません。
- `delimited_field` (関数) — `delimited_fieldfield_number: int, payload: bytes -> bytes`
  docstring・直前のコメントはありません。
- `string_field` (関数) — `string_fieldfield_number: int, value: str -> bytes`
  docstring・直前のコメントはありません。
- `bytes_field` (関数) — `bytes_fieldfield_number: int, value: bytes -> bytes`
  docstring・直前のコメントはありません。
- `read_varint` (関数) — `read_varintdata: bytes, offset: int -> Tuple[int, int]`
  docstring・直前のコメントはありません。
- `read_key` (関数) — `read_keydata: bytes, offset: int -> Tuple[int, int, int]`
  docstring・直前のコメントはありません。
- `read_delimited` (関数) — `read_delimiteddata: bytes, offset: int -> Tuple[bytes, int]`
  docstring・直前のコメントはありません。
- `skip_field` (関数) — `skip_fielddata: bytes, offset: int, wire_type: int -> int`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__noise___proto -->

## musegadget.noise.envelope

<!-- source: linux/src/musegadget/noise/envelope.py -->
<!-- item: musegadget__noise__envelope -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.noise.envelope`

### 説明

この項目に、付随する説明コメントや docstring は出典ファイルにありません。定義そのものが意味の根拠です。

### 公開シンボル

- `ServiceType` (クラス) — `class ServiceType(IntEnum)`
  docstring・直前のコメントはありません。
- `ResetCode` (クラス) — `class ResetCode(IntEnum)`
  docstring・直前のコメントはありません。
- `Header` (クラス) — `class Header`
  docstring・直前のコメントはありません。
- `ApplicationRequest` (クラス) — `class ApplicationRequest`
  docstring・直前のコメントはありません。
- `ApplicationResponse` (クラス) — `class ApplicationResponse`
  docstring・直前のコメントはありません。
- `BodyChunk` (クラス) — `class BodyChunk`
  docstring・直前のコメントはありません。
- `Reset` (クラス) — `class Reset`
  docstring・直前のコメントはありません。
- `ServiceFrameValue` (定数) — `ServiceFrameValue = Union[ApplicationRequest, ApplicationResponse, BodyChunk, Reset]`
  docstring・直前のコメントはありません。
- `ServiceFrame` (クラス) — `class ServiceFrame`
  docstring・直前のコメントはありません。
- `ServiceRequest` (クラス) — `class ServiceRequest`
  docstring・直前のコメントはありません。
- `ServiceResponse` (クラス) — `class ServiceResponse`
  docstring・直前のコメントはありません。
- `encode_header` (関数) — `encode_headerheader: Header -> bytes`
  docstring・直前のコメントはありません。
- `decode_header` (関数) — `decode_headerdata: bytes -> Header`
  docstring・直前のコメントはありません。
- `encode_application_request` (関数) — `encode_application_requestrequest: ApplicationRequest -> bytes`
  docstring・直前のコメントはありません。
- `decode_application_request` (関数) — `decode_application_requestdata: bytes -> ApplicationRequest`
  docstring・直前のコメントはありません。
- `encode_application_response` (関数) — `encode_application_responseresponse: ApplicationResponse -> bytes`
  docstring・直前のコメントはありません。
- `decode_application_response` (関数) — `decode_application_responsedata: bytes -> ApplicationResponse`
  docstring・直前のコメントはありません。
- `encode_body_chunk` (関数) — `encode_body_chunkchunk: BodyChunk -> bytes`
  docstring・直前のコメントはありません。
- `decode_body_chunk` (関数) — `decode_body_chunkdata: bytes -> BodyChunk`
  docstring・直前のコメントはありません。
- `encode_reset` (関数) — `encode_resetreset: Reset -> bytes`
  docstring・直前のコメントはありません。
- `decode_reset` (関数) — `decode_resetdata: bytes -> Reset`
  docstring・直前のコメントはありません。
- `encode_service_frame` (関数) — `encode_service_frameframe: ServiceFrame -> bytes`
  docstring・直前のコメントはありません。
- `decode_service_frame` (関数) — `decode_service_framedata: bytes -> ServiceFrame`
  docstring・直前のコメントはありません。
- `encode_service_request` (関数) — `encode_service_requestrequest: ServiceRequest -> bytes`
  docstring・直前のコメントはありません。
- `decode_service_request` (関数) — `decode_service_requestdata: bytes -> ServiceRequest`
  docstring・直前のコメントはありません。
- `encode_service_response` (関数) — `encode_service_responseresponse: ServiceResponse -> bytes`
  docstring・直前のコメントはありません。
- `decode_service_response` (関数) — `decode_service_responsedata: bytes -> ServiceResponse`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__noise__envelope -->

## musegadget.noise.framing

<!-- source: linux/src/musegadget/noise/framing.py -->
<!-- item: musegadget__noise__framing -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.noise.framing`

### 説明

この項目に、付随する説明コメントや docstring は出典ファイルにありません。定義そのものが意味の根拠です。

### 公開シンボル

- `MAX_CHUNK_PAYLOAD` (定数) — `MAX_CHUNK_PAYLOAD = 65489`
  docstring・直前のコメントはありません。
- `MAX_PENDING_ASSEMBLIES` (定数) — `MAX_PENDING_ASSEMBLIES = 16`
  docstring・直前のコメントはありません。
- `MAX_TOTAL_CHUNKS` (定数) — `MAX_TOTAL_CHUNKS = 256`
  docstring・直前のコメントはありません。
- `MAX_ASSEMBLY_BYTES` (定数) — `MAX_ASSEMBLY_BYTES = 16 * 1024 * 1024`
  docstring・直前のコメントはありません。
- `ASSEMBLY_TTL_SECONDS` (定数) — `ASSEMBLY_TTL_SECONDS = 60`
  docstring・直前のコメントはありません。
- `NoiseTransportFrame` (クラス) — `class NoiseTransportFrame`
  docstring・直前のコメントはありません。
- `encode_noise_frame` (関数) — `encode_noise_frameframe: NoiseTransportFrame -> bytes`
  docstring・直前のコメントはありません。
- `decode_noise_frame` (関数) — `decode_noise_framedata: bytes -> NoiseTransportFrame`
  docstring・直前のコメントはありません。
- `encode_noise_frames` (関数) — `encode_noise_framesdata: bytes, chunk_id: Optional[int]=None -> list`
  docstring・直前のコメントはありません。
- `NoiseFrameDecoder` (クラス) — `class NoiseFrameDecoder`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__noise__framing -->

## musegadget.noise.noise_xx

<!-- source: linux/src/musegadget/noise/noise_xx.py -->
<!-- item: musegadget__noise__noise_xx -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.noise.noise_xx`

### 説明

この項目に、付随する説明コメントや docstring は出典ファイルにありません。定義そのものが意味の根拠です。

### 公開シンボル

- `PROTOCOL_NAME` (定数) — `PROTOCOL_NAME = b'Noise_XX_25519_AESGCM_SHA256'`
  docstring・直前のコメントはありません。
- `DH_KEY_LEN` (定数) — `DH_KEY_LEN = 32`
  docstring・直前のコメントはありません。
- `AEAD_TAG_LEN` (定数) — `AEAD_TAG_LEN = 16`
  docstring・直前のコメントはありません。
- `MIN_MSG2_LEN` (定数) — `MIN_MSG2_LEN = DH_KEY_LEN + (DH_KEY_LEN + AEAD_TAG_LEN) + AEAD_TAG_LEN`
  docstring・直前のコメントはありません。
- `MIN_MSG3_LEN` (定数) — `MIN_MSG3_LEN = DH_KEY_LEN + AEAD_TAG_LEN + AEAD_TAG_LEN`
  docstring・直前のコメントはありません。
- `MAX_SAFE_NONCE` (定数) — `MAX_SAFE_NONCE = (1 << 53) - 1`
  docstring・直前のコメントはありません。
- `ALL_ZEROS_32` (定数) — `ALL_ZEROS_32 = b'\x00' * 32`
  docstring・直前のコメントはありません。
- `X25519_LOW_ORDER_POINTS` (定数) — `X25519_LOW_ORDER_POINTS = (bytes(32), bytes([1]) + bytes(31), bytes([224, 235, 122, 124, 59, 65, 184, 174, 22, 86, 227, 250, 241, 159, 196, 106, 218, 9, 141, 235, 156, 50, 177, 253, 1...`
  docstring・直前のコメントはありません。
- `NoiseProtocolError` (クラス) — `class NoiseProtocolError(RuntimeError)`
  Raised when a Noise handshake or transport state machine is violated.
- `build_nonce_iv` (関数) — `build_nonce_ivnonce: int -> bytes`
  docstring・直前のコメントはありません。
- `CipherState` (クラス) — `class CipherState`
  docstring・直前のコメントはありません。
- `NoiseXXInitiator` (クラス) — `class NoiseXXInitiator`
  docstring・直前のコメントはありません。
- `NoiseXXResponder` (クラス) — `class NoiseXXResponder`
  Test responder for protocol verification.

<!-- /item: musegadget__noise__noise_xx -->

## musegadget.noise.transport

<!-- source: linux/src/musegadget/noise/transport.py -->
<!-- item: musegadget__noise__transport -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.noise.transport`

### 説明

この項目に、付随する説明コメントや docstring は出典ファイルにありません。定義そのものが意味の根拠です。

### 公開シンボル

- `EMPTY_AD` (定数) — `EMPTY_AD = b''`
  docstring・直前のコメントはありません。
- `SERVICE_MAP` (定数) — `SERVICE_MAP = {'daemon': ServiceType.SERVICE_DAEMON, 'sentinel': ServiceType.SERVICE_SENTINEL, 'vault': ServiceType.SERVICE_VAULT, 'authd': ServiceType.SERVICE_AUTHD, 'gad...`
  docstring・直前のコメントはありません。
- `EncryptedFrames` (クラス) — `class EncryptedFrames`
  docstring・直前のコメントはありません。
- `DecryptedFrame` (クラス) — `class DecryptedFrame`
  docstring・直前のコメントはありません。
- `NoiseTransport` (クラス) — `class NoiseTransport`
  docstring・直前のコメントはありません。
- `decode_request_envelope` (関数) — `decode_request_envelopedata: bytes -> ServiceFrame`
  docstring・直前のコメントはありません。
- `encode_response_envelope` (関数) — `encode_response_envelopeframe: ServiceFrame -> bytes`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__noise__transport -->

## musegadget.pair

<!-- source: linux/src/musegadget/pair.py -->
<!-- item: musegadget__pair -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.pair`

### 説明

Pair this device with the Muse app over Bluetooth and save the pairing.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger('musegadget')`
  docstring・直前のコメントはありません。
- `SETUP_WINDOW_S` (定数) — `SETUP_WINDOW_S = 600`
  docstring・直前のコメントはありません。
- `BLE_SHUTDOWN_DELAY_S` (定数) — `BLE_SHUTDOWN_DELAY_S = 1.5`
  docstring・直前のコメントはありません。
- `PairOutcome` (クラス) — `class PairOutcome(enum.Enum)`
  docstring・直前のコメントはありません。
- `PairResult` (クラス) — `class PairResult`
  docstring・直前のコメントはありません。
- `SetupWindow` (クラス) — `class SetupWindow`
  What the user needs once Bluetooth setup is open.
- `pair` (関数) — `pair*, on_open: Callable[[SetupWindow], None], force: bool=False, timeout_s: int=SETUP_WINDOW_S -> PairResult`
  Open Bluetooth setup until the Muse app pairs this device or ``timeout_s`` passes.

  Reads the SDK token and the device identity from the state directory and
  saves the pairing on success. It prints nothing. ``on_open`` runs once
  setup is about to open, so the caller can tell the user what to do.
  Raises ``tls.TrustStoreError`` first if the system trust store isn't
  safe to use, since pairing checks the device token with the Muse API.

<!-- /item: musegadget__pair -->

## musegadget.pairing

<!-- source: linux/src/musegadget/pairing.py -->
<!-- item: musegadget__pairing -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.pairing`

### 説明

Device side of Muse Gadget BLE pairing, protocol version 5.

Community mode only: ``pairing_auth`` is ``"none"`` (no manufacturer proof)
and the policy is ``confirm_app``, so a valid client-finished record confirms
the session without a physical button. The wire format, transcript, key
schedule and record encryption match the ESP32 reference firmware so the
existing Muse apps pair with it unchanged.

Community pairing protects setup secrets from passive observers. It does not
authenticate the ECDH peer, so it cannot stop an active man-in-the-middle.

### 公開シンボル

- `PAIRING_VERSION` (定数) — `PAIRING_VERSION = 5`
  docstring・直前のコメントはありません。
- `PAIRING_MODEL` (定数) — `PAIRING_MODEL = 'hatch_link'`
  docstring・直前のコメントはありません。
- `PAIRING_SUITE` (定数) — `PAIRING_SUITE = 'p256-hkdf-sha256-aes-gcm-v1'`
  docstring・直前のコメントはありません。
- `POLICY_BUTTON` (定数) — `POLICY_BUTTON = 'confirm_press'`
  docstring・直前のコメントはありません。
- `POLICY_APP` (定数) — `POLICY_APP = 'confirm_app'`
  docstring・直前のコメントはありません。
- `AUTH_OFFICIAL` (定数) — `AUTH_OFFICIAL = 'fleet_ecdsa_p256_v1'`
  docstring・直前のコメントはありません。
- `AUTH_COMMUNITY` (定数) — `AUTH_COMMUNITY = 'none'`
  docstring・直前のコメントはありません。
- `BUTTON_CONFIRM_TIMEOUT_S` (定数) — `BUTTON_CONFIRM_TIMEOUT_S = 60`
  docstring・直前のコメントはありません。
- `RECORD_LABEL` (定数) — `RECORD_LABEL = 'hatch-link ble setup v1'`
  docstring・直前のコメントはありません。
- `SESSION_ID_LABEL` (定数) — `SESSION_ID_LABEL = b'hatch-link session id v1'`
  docstring・直前のコメントはありません。
- `CLIENT_FINISHED_TIMEOUT_S` (定数) — `CLIENT_FINISHED_TIMEOUT_S = 60`
  docstring・直前のコメントはありません。
- `CONFIRMED_TIMEOUT_S` (定数) — `CONFIRMED_TIMEOUT_S = 120`
  docstring・直前のコメントはありません。
- `PROVISIONING_TIMEOUT_S` (定数) — `PROVISIONING_TIMEOUT_S = 120`
  docstring・直前のコメントはありません。
- `ERROR_INVALID_HELLO` (定数) — `ERROR_INVALID_HELLO = 'error_pairing_invalid_hello'`
  docstring・直前のコメントはありません。
- `ERROR_DECRYPT` (定数) — `ERROR_DECRYPT = 'error_pairing_decrypt'`
  docstring・直前のコメントはありません。
- `PairingError` (クラス) — `class PairingError(Exception)`
  A handshake step failed; ``status`` is the wire error to report.
- `PairingState` (クラス) — `class PairingState(enum.Enum)`
  docstring・直前のコメントはありません。
- `b64url_encode` (関数) — `b64url_encodedata: bytes -> str`
  docstring・直前のコメントはありません。
- `b64url_decode` (関数) — `b64url_decodetext: object, max_chars: int=_MAX_B64_CHARS -> bytes`
  Decode unpadded base64url, rejecting anything the firmware rejects.
- `parse_counter` (関数) — `parse_countertext: object -> int`
  docstring・直前のコメントはありません。
- `build_transcript` (関数) — `build_transcript*, community: bool, auth_epoch: int, policy: str, device_id: str, node_id: str, mac: str, firmware_version: str, mobile_pub: str, device_pub: str, mobile_nonce: str, device_nonce: str -> str`
  Canonical v5 transcript; SHA-256 of it is the ``transcript_hash``.
- `derive_session_keys` (関数) — `derive_session_keysecdh_secret: bytes, mobile_nonce: bytes, device_nonce: bytes, transcript_hash: bytes -> tuple[bytes, bytes, bytes]`
  Return ``(mobile_tx_key, mobile_rx_key, session_id)``.

  ``mobile_tx_key`` decrypts records the device receives and
  ``mobile_rx_key`` encrypts records it sends.
- `record_nonce` (関数) — `record_noncedirection: int, counter: int -> bytes`
  docstring・直前のコメントはありません。
- `record_aad` (関数) — `record_aadsession_id_b64: str, direction: int, counter: int -> bytes`
  docstring・直前のコメントはありません。
- `PairingSession` (クラス) — `class PairingSession`
  One device's pairing state; safe to call from several threads.

  Methods that advance the handshake return a nonzero *generation* token.
  Deferred work (Wi-Fi joins, provisioning) should hold on to it and check
  :meth:`is_current` before acting, so work from an abandoned attempt can't
  act on a newer one.

<!-- /item: musegadget__pairing -->

## musegadget.reaper

<!-- source: linux/src/musegadget/reaper.py -->
<!-- item: musegadget__reaper -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.reaper`

### 説明

Reaping adopted orphans when the service runs as PID 1.

In a container whose entrypoint ends in
``exec musegadget run``, the daemon *is* PID 1. When a process's
parent exits first, the kernel reparents the orphan to PID 1, and only
PID 1 can reap it. The daemon spawns plenty of helpers (shells, browser
subprocesses) whose grandchildren can be orphaned this way; with nobody
reaping them they stay zombies forever — thousands over a long uptime.

A background thread here drains every exited child with
``waitpid(-1, WNOHANG)``. That races with :class:`subprocess.Popen`,
which expects to reap its own children and read their exit status, so
drained statuses are stashed by pid and :class:`ReapingPopen` consults
the stash before waiting itself. Exit codes therefore stay exact for
children the service spawned on purpose, while adopted orphans — whose
status nobody will ever ask for — are reaped instead of piling up.

The reaper only starts when this process is PID 1; anywhere else the
children's own init does this job and the stash is never consulted
because it is always empty.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `drain_children` (関数) — `drain_children -> int`
  Reap every exited child, stashing exit statuses. Returns the count.
- `ChildReaper` (クラス) — `class ChildReaper`
  Polls for exited children and reaps them into the status stash.
- `ReapingPopen` (クラス) — `class ReapingPopen(subprocess.Popen)`
  A Popen whose exit status may already have been reaped and stashed.
- `run` (関数) — `run*popenargs, timeout=None, check=False, input=None, capture_output=False, **kwargs -> subprocess.CompletedProcess`
  Drop-in for subprocess.run that survives the reaper.

  subprocess.run builds a plain Popen, whose wait would miss a status
  the reaper already drained (and report exit code 0). Route through
  ReapingPopen instead, keeping subprocess.run's semantics for the
  arguments the service's callers use: timeout (kill, wait, and raise
  TimeoutExpired with the output captured so far), check, input and
  capture_output.
- `start_child_reaper` (関数) — `start_child_reaper -> bool`
  Start the orphan reaper if this process is PID 1. Returns started.

<!-- /item: musegadget__reaper -->

## musegadget.rtc

<!-- source: linux/src/musegadget/rtc/__init__.py -->
<!-- item: musegadget__rtc -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.rtc`

### 説明

Media for video calls: a dependency-light RTP/SRTP client (see video_call).

<!-- /item: musegadget__rtc -->

## musegadget.rtc.join

<!-- source: linux/src/musegadget/rtc/join.py -->
<!-- item: musegadget__rtc__join -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.rtc.join`

### 説明

The media-only call JOIN: request encoding and response decoding.

A JOIN is a Thrift Compact message header followed by a message body. The client mints every credential: ICE fragments and
passwords for both ends, a DTLS identity for each end (required fields, unused
because the SRTP key travels in the JOIN), and the SRTP master key.

### 公開シンボル

- `AUDIO_TRACK_ASSISTANT` (定数) — `AUDIO_TRACK_ASSISTANT = 1`
  docstring・直前のコメントはありません。
- `VIDEO_TRACK_ASSISTANT` (定数) — `VIDEO_TRACK_ASSISTANT = 2`
  docstring・直前のコメントはありません。
- `VIDEO_TRACK_NONE` (定数) — `VIDEO_TRACK_NONE = 8`
  docstring・直前のコメントはありません。
- `DTLS_ACTIVE` (定数) — `DTLS_ACTIVE = 1`
  docstring・直前のコメントはありません。
- `ENDPOINT_TYPES` (定数) — `ENDPOINT_TYPES = {'META_AI': 2, 'HATCH': 8}`
  The media endpoint's `vip_type`, as the JOIN's numeric code.
- `MAX_RESPONSE_BYTES` (定数) — `MAX_RESPONSE_BYTES = 16 * 1024`
  docstring・直前のコメントはありません。
- `session_params` (関数) — `session_paramsthread_id: str | None -> bytes`
  The call's session parameters: use case, callee, entry point and thread.
- `JoinOffer` (クラス) — `class JoinOffer`
  docstring・直前のコメントはありません。
- `JoinAnswer` (クラス) — `class JoinAnswer`
  docstring・直前のコメントはありません。
- `build_join` (関数) — `build_join*, thread_id: str | None, edge_host: str, edge_port: int, vip_type: int, video: bool -> JoinOffer`
  docstring・直前のコメントはありません。
- `parse_join_response` (関数) — `parse_join_responsepayload: bytes -> JoinAnswer`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__rtc__join -->

## musegadget.rtc.media

<!-- source: linux/src/musegadget/rtc/media.py -->
<!-- item: musegadget__rtc__media -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.rtc.media`

### 説明

Call media over ICE-lite: UDP with ICE-TCP (RFC 4571) fallback, SRTP, RTP.

### 公開シンボル

- `OPUS_PT` (定数) — `OPUS_PT = 111`
  docstring・直前のコメントはありません。
- `H264_PT` (定数) — `H264_PT = 127`
  docstring・直前のコメントはありません。
- `CLIENT_AUDIO_SSRC` (定数) — `CLIENT_AUDIO_SSRC = 100`
  docstring・直前のコメントはありません。
- `CLIENT_VIDEO_SSRC` (定数) — `CLIENT_VIDEO_SSRC = 101`
  docstring・直前のコメントはありません。
- `SERVER_AUDIO_SSRC` (定数) — `SERVER_AUDIO_SSRC = 200`
  docstring・直前のコメントはありません。
- `SERVER_VIDEO_SSRC` (定数) — `SERVER_VIDEO_SSRC = 201`
  docstring・直前のコメントはありません。
- `CHECK_INTERVAL` (定数) — `CHECK_INTERVAL = 0.2`
  docstring・直前のコメントはありません。
- `CONSENT_INTERVAL` (定数) — `CONSENT_INTERVAL = 4.0`
  docstring・直前のコメントはありません。
- `CONSENT_TIMEOUT` (定数) — `CONSENT_TIMEOUT = 30.0`
  docstring・直前のコメントはありません。
- `CHECK_RESPONSE_WINDOW` (定数) — `CHECK_RESPONSE_WINDOW = 5.0`
  docstring・直前のコメントはありません。
- `MediaStats` (クラス) — `class MediaStats`
  docstring・直前のコメントはありません。
- `MediaSession` (クラス) — `class MediaSession`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__rtc__media -->

## musegadget.rtc.opus

<!-- source: linux/src/musegadget/rtc/opus.py -->
<!-- item: musegadget__rtc__opus -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.rtc.opus`

### 説明

Opus encode/decode through the system libopus (ctypes; no Python package).

### 公開シンボル

- `OpusUnavailable` (クラス) — `class OpusUnavailable(RuntimeError)`
  docstring・直前のコメントはありません。
- `ensure_available` (関数) — `ensure_available -> None`
  Raise OpusUnavailable now rather than mid-call.
- `OpusEncoder` (クラス) — `class OpusEncoder`
  Mono 48 kHz, 20 ms frames of PCM16 little-endian.
- `OpusDecoder` (クラス) — `class OpusDecoder`
  Decodes to mono 48 kHz PCM16 little-endian.

<!-- /item: musegadget__rtc__opus -->

## musegadget.rtc.rtp

<!-- source: linux/src/musegadget/rtc/rtp.py -->
<!-- item: musegadget__rtc__rtp -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.rtc.rtp`

### 説明

RTP parsing, H.264 depacketization (RFC 6184), and small RTCP builders.

### 公開シンボル

- `START_CODE` (定数) — `START_CODE = b'\x00\x00\x00\x01'`
  docstring・直前のコメントはありません。
- `is_rtcp` (関数) — `is_rtcpdata: bytes -> bool`
  docstring・直前のコメントはありません。
- `RtpPacket` (クラス) — `class RtpPacket`
  docstring・直前のコメントはありません。
- `parse_rtp` (関数) — `parse_rtpdata: bytes -> RtpPacket`
  docstring・直前のコメントはありません。
- `build_rtp` (関数) — `build_rtppayload_type: int, seq: int, timestamp: int, ssrc: int, payload: bytes, marker: bool=False -> bytes`
  docstring・直前のコメントはありません。
- `build_pli` (関数) — `build_plisender_ssrc: int, media_ssrc: int -> bytes`
  docstring・直前のコメントはありません。
- `MAX_UNIT_BYTES` (定数) — `MAX_UNIT_BYTES = 2 * 1024 * 1024`
  docstring・直前のコメントはありません。
- `MAX_UNIT_NALS` (定数) — `MAX_UNIT_NALS = 256`
  docstring・直前のコメントはありません。
- `H264Depacketizer` (クラス) — `class H264Depacketizer`
  Reassemble RTP H.264 into Annex-B access units; drops a unit on loss or overflow.
- `sps_dimensions` (関数) — `sps_dimensionsaccess_unit: bytes -> tuple[int, int] | None`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__rtc__rtp -->

## musegadget.rtc.srtp

<!-- source: linux/src/musegadget/rtc/srtp.py -->
<!-- item: musegadget__rtc__srtp -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.rtc.srtp`

### 説明

SRTP/SRTCP with AES_CM_128_HMAC_SHA1_80 (RFC 3711), keyed directly.

The call's JOIN carries one 30-byte master key+salt, used for both
directions; streams are told apart by SSRC.

### 公開シンボル

- `TAG_LEN` (定数) — `TAG_LEN = 10`
  docstring・直前のコメントはありません。
- `MASTER_KEY_LEN` (定数) — `MASTER_KEY_LEN = 16`
  docstring・直前のコメントはありません。
- `MASTER_SALT_LEN` (定数) — `MASTER_SALT_LEN = 14`
  docstring・直前のコメントはありません。
- `SrtpError` (クラス) — `class SrtpError(Exception)`
  docstring・直前のコメントはありません。
- `rtp_header_len` (関数) — `rtp_header_lenpacket: bytes -> int`
  docstring・直前のコメントはありません。
- `MAX_STREAMS` (定数) — `MAX_STREAMS = 16`
  docstring・直前のコメントはありません。
- `SrtpSession` (クラス) — `class SrtpSession`
  One direction-agnostic SRTP context keyed by a 30-byte master key+salt.

<!-- /item: musegadget__rtc__srtp -->

## musegadget.rtc.stun

<!-- source: linux/src/musegadget/rtc/stun.py -->
<!-- item: musegadget__rtc__stun -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.rtc.stun`

### 説明

Minimal STUN for ICE-lite connectivity checks and consent (RFC 5389/8445).

### 公開シンボル

- `MAGIC` (定数) — `MAGIC = 554869826`
  docstring・直前のコメントはありません。
- `BINDING_REQUEST` (定数) — `BINDING_REQUEST = 1`
  docstring・直前のコメントはありません。
- `BINDING_SUCCESS` (定数) — `BINDING_SUCCESS = 257`
  docstring・直前のコメントはありません。
- `USERNAME` (定数) — `USERNAME = 6`
  docstring・直前のコメントはありません。
- `MESSAGE_INTEGRITY` (定数) — `MESSAGE_INTEGRITY = 8`
  docstring・直前のコメントはありません。
- `PRIORITY` (定数) — `PRIORITY = 36`
  docstring・直前のコメントはありません。
- `USE_CANDIDATE` (定数) — `USE_CANDIDATE = 37`
  docstring・直前のコメントはありません。
- `FINGERPRINT` (定数) — `FINGERPRINT = 32808`
  docstring・直前のコメントはありません。
- `ICE_CONTROLLING` (定数) — `ICE_CONTROLLING = 32810`
  docstring・直前のコメントはありません。
- `is_stun` (関数) — `is_stundata: bytes -> bool`
  docstring・直前のコメントはありません。
- `binding_request` (関数) — `binding_requestusername: str, password: str, priority: int, tie_breaker: int, *, nominate: bool=True -> tuple[bytes, bytes]`
  Return (packet, transaction id) for a controlling check, nominating the path if asked.
- `parse_response` (関数) — `parse_responsedata: bytes, txid: bytes, password: str -> bool`
  True for an authenticated success response to txid; False for anything else.

<!-- /item: musegadget__rtc__stun -->

## musegadget.server_hosts

<!-- source: linux/src/musegadget/server_hosts.py -->
<!-- item: musegadget__server_hosts -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.server_hosts`

### 説明

The servers the device sends its account and VM credentials to.

Pairing names them (provision_v2's api_url, api_url_v2 and noise_host), so the
client takes only the ones the Muse app sends, exactly as it sends them: other
names under the same domains aren't Muse's API or its Noise ingress.
``MUSEGADGET_CUSTOM_SERVER_HOSTS=1`` (``config.custom_server_hosts()``) lifts
the check for development. A missing or empty value means the default and
always passes. The ESP32 firmware's ``muse_server_hosts.h`` takes the same.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `API_URLS` (定数) — `API_URLS = ('https://api.muse.ai', 'https://hatch-api.meta.ai')`
  An API base: the origin alone, since API paths are appended to it.
- `NOISE_HOST` (定数) — `NOISE_HOST = 'hatch.metaaivm.com'`
  The Noise host: a bare hostname, dialled on port 443.
- `NOISE_HOSTS` (定数) — `NOISE_HOSTS = (NOISE_HOST,)`
  docstring・直前のコメントはありません。
- `api_allowed` (関数) — `api_allowedurl: object -> bool`
  docstring・直前のコメントはありません。
- `noise_allowed` (関数) — `noise_allowedhost: object -> bool`
  docstring・直前のコメントはありません。
- `noise_host` (関数) — `noise_hostsaved: object -> str`
  The Noise host to dial: ``saved``, or the default for none or one not allowed.

<!-- /item: musegadget__server_hosts -->

## musegadget.service

<!-- source: linux/src/musegadget/service.py -->
<!-- item: musegadget__service -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.service`

### 説明

Keep a paired device connected to its Muse.

Each round fetches the leased VMs with the device token (which also yields a
fresh per-VM bearer), connects to the default VM and serves commands until
the connection ends. Failures back off exponentially. A session that stayed
up for a while resets the backoff. The device token is rotated before it
expires, and immediately if the API rejects it.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `DEFAULT_NOISE_HOST` (定数) — `DEFAULT_NOISE_HOST = server_hosts.NOISE_HOST`
  docstring・直前のコメントはありません。
- `BACKOFF_BASE_S` (定数) — `BACKOFF_BASE_S = 2.0`
  docstring・直前のコメントはありません。
- `BACKOFF_MAX_S` (定数) — `BACKOFF_MAX_S = 60.0`
  docstring・直前のコメントはありません。
- `AUTH_BACKOFF_MIN_S` (定数) — `AUTH_BACKOFF_MIN_S = 15.0`
  docstring・直前のコメントはありません。
- `HEALTHY_SESSION_S` (定数) — `HEALTHY_SESSION_S = 30.0`
  docstring・直前のコメントはありません。
- `HEALTHY_RECONNECT_S` (定数) — `HEALTHY_RECONNECT_S = 1.0`
  docstring・直前のコメントはありません。
- `UNPAIRED_POLL_S` (定数) — `UNPAIRED_POLL_S = 30.0`
  docstring・直前のコメントはありません。
- `LOCAL_WRITE_TIMEOUT_S` (定数) — `LOCAL_WRITE_TIMEOUT_S = 10`
  docstring・直前のコメントはありません。
- `MAX_LOCAL_REQUEST` (定数) — `MAX_LOCAL_REQUEST = 4 * 1024 * 1024`
  docstring・直前のコメントはありません。
- `MAX_WAIT_S` (定数) — `MAX_WAIT_S = 600`
  docstring・直前のコメントはありません。
- `REPLY_POLL_S` (定数) — `REPLY_POLL_S = 0.5`
  docstring・直前のコメントはありません。
- `CLEANUP_S` (定数) — `CLEANUP_S = 2.0`
  docstring・直前のコメントはありません。
- `MAX_HELD_EVENTS` (定数) — `MAX_HELD_EVENTS = 64`
  docstring・直前のコメントはありません。
- `MAX_HELD_TEXT_BYTES` (定数) — `MAX_HELD_TEXT_BYTES = 64 * 1024`
  docstring・直前のコメントはありません。
- `OWNER_POLL_S` (定数) — `OWNER_POLL_S = 1.0`
  How often a session checks that its pairing is still the one saved (a local unpair or pairing changes it).
- `TOKEN_REFRESH_AGE_S` (定数) — `TOKEN_REFRESH_AGE_S = 3 * 3600`
  Device access tokens live about 4 hours; rotate at 3.
- `TOKEN_RETRY_S` (定数) — `TOKEN_RETRY_S = 300`
  docstring・直前のコメントはありません。
- `select_vm` (関数) — `select_vmvms: list[dict], preferred_vm_id: object=None -> dict | None`
  The VM to connect to: the one setup named, else the default, else the first.

  ``preferred_vm_id`` is the VM the Muse app was connected to during setup
  (pairing.json), matched against the id a session would connect with
  (``muse_api.vm_session_id()``, as on the ESP32; a VM's name is never an id).
  One that fetch_vms no longer lists (a reset replaced it, say) is passed over
  for the account's default, as on the ESP32
  (``protocols/test-vectors/vm-select-v1.json``).
- `forget_owner_of` (関数) — `forget_owner_ofpairing: dict -> None`
  The owner of `pairing` is gone: their state goes (config.forget_owner), unless the device was paired again
  while the session that heard it ran, whose new owner's state stays.
- `Backoff` (クラス) — `class Backoff`
  docstring・直前のコメントはありません。
- `Service` (クラス) — `class Service`
  docstring・直前のコメントはありません。
- `send_and_wait` (非同期関数) — `send_and_waitsession: LinkSession, send, session_id: str | None, wait_s: float -> dict`
  Send a message with ``send()`` and wait up to ``wait_s`` seconds in all for Muse's answer.

  The chat subscription opens before the message goes. As on the ESP32
  firmware, the answer is what follows the message's own ``message.user``
  event, or what names the message as its parent; a :class:`MuseTurn` picks
  the replies out of that. A side chat Muse doesn't know yet is created by
  the message, so the message goes first and the chat's replies are the answer.

  Returns ``send()``'s result, plus ``"reply"`` once Muse acknowledged the
  message: the text of its answer (blank-line separated when it sent several
  messages, "" when it finished without text), or None when no answer came,
  with ``"detail"`` saying why. ``"partial"`` is true when the wait ran out
  while Muse was still answering. A send Muse didn't acknowledge in time
  returns ``"sent": "unknown"``.
- `run_service` (関数) — `run_serviceidentity: Identity, executor: Executor, sdk_token: str | None=None, make_service=Service -> None`
  Serve until a signal stops it, with the local socket, orphans reaped as PID 1 and a crash noted for the next
  run to report. ``make_service`` builds the service from these arguments (a Service subclass, say).

<!-- /item: musegadget__service -->

## musegadget.streaming

<!-- source: linux/src/musegadget/streaming.py -->
<!-- item: musegadget__streaming -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.streaming`

### 説明

Bounded, duplex HTTP response streams over a LinkSession.

A slow consumer fails its own stream rather than blocking control or other
requests on the multiplexed connection. Callers must close streams (prefer
``async with``), including when they abandon a response before EOF.

### 公開シンボル

- `MAX_BUFFER_BYTES` (定数) — `MAX_BUFFER_BYTES = 2 * 1024 * 1024`
  docstring・直前のコメントはありません。
- `MAX_BUFFER_CHUNKS` (定数) — `MAX_BUFFER_CHUNKS = 256`
  docstring・直前のコメントはありません。
- `MAX_LINE_BYTES` (定数) — `MAX_LINE_BYTES = 1024 * 1024`
  docstring・直前のコメントはありません。
- `MAX_ERROR_BYTES` (定数) — `MAX_ERROR_BYTES = 64 * 1024`
  docstring・直前のコメントはありません。
- `MAX_SEND_BYTES` (定数) — `MAX_SEND_BYTES = 64 * 1024`
  docstring・直前のコメントはありません。
- `HTTPStatusError` (クラス) — `class HTTPStatusError(ConnectionError)`
  docstring・直前のコメントはありません。
- `StreamingRequest` (クラス) — `class StreamingRequest`
  One request with independent input and output lifetimes; one reader.

  ``send_body`` sends immediately; ``half_close`` ends only the upload.
  ``wait_response`` validates the HTTP status. Iteration yields bytes as they
  arrive, not a buffered response. All receive queues and send chunks have
  hard bounds. An overflow is an error, never silent audio loss.
- `read_ndjson` (非同期関数) — `read_ndjsonstream, *, max_line_bytes: int=MAX_LINE_BYTES`
  Yield objects from arbitrarily fragmented UTF-8 NDJSON, bounded per line.

  LF is required even on the last record; CRLF and blank lines are accepted.
  Malformed JSON/UTF-8, non-object records and a truncated final line fail
  explicitly. Extra fields and unknown event types are the caller's concern.

<!-- /item: musegadget__streaming -->

## musegadget.terminal_chat

<!-- source: linux/src/musegadget/terminal_chat.py -->
<!-- item: musegadget__terminal_chat -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.terminal_chat`

### 説明

Unprivileged text chat through the running service's Unix socket.

### 公開シンボル

- `MAX_RECORD` (定数) — `MAX_RECORD = 2 * 1024 * 1024`
  docstring・直前のコメントはありません。
- `MAX_INPUT` (定数) — `MAX_INPUT = 64 * 1024`
  docstring・直前のコメントはありません。
- `TURN_TIMEOUT` (定数) — `TURN_TIMEOUT = 15 * 60`
  docstring・直前のコメントはありません。
- `MAX_QUEUED_MESSAGES` (定数) — `MAX_QUEUED_MESSAGES = 16`
  docstring・直前のコメントはありません。
- `LiveUsers` (クラス) — `class LiveUsers`
  Live user messages, with bounded ID-based suppression of local echoes.
- `LiveReplies` (クラス) — `class LiveReplies`
  A bounded view of all assistant replies on one subscription.
- `run_chat` (非同期関数) — `run_chatsession_id=None, *, input_reader=None, output=None`
  Run until user exit or a connection error; never open credential files.
- `run_until_interrupted` (非同期関数) — `run_until_interruptedsession_id=None`
  run_chat, ending through cancellation on Ctrl-C so its cleanup always runs.

  A KeyboardInterrupt raised inside the event loop (Python before 3.11) can
  strand tasks and hang cleanup. A second Ctrl-C interrupts as usual.
- `command` (関数) — `commandargs`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__terminal_chat -->

## musegadget.terminal_chat_ui

<!-- source: linux/src/musegadget/terminal_chat_ui.py -->
<!-- item: musegadget__terminal_chat_ui -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.terminal_chat_ui`

### 説明

Compact terminal chat, with a persistent status and input row.

### 公開シンボル

- `PlainDisplay` (クラス) — `class PlainDisplay`
  Readable output for pipes and terminals without cursor support.
- `TerminalDisplay` (クラス) — `class TerminalDisplay`
  A bounded transcript above a growing editor and a fixed status row.

<!-- /item: musegadget__terminal_chat_ui -->

## musegadget.tls

<!-- source: linux/src/musegadget/tls.py -->
<!-- item: musegadget__tls -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.tls`

### 説明

TLS client context: the system trust store, checked before use.

Every HTTPS and WSS connection uses this one context. It is OpenSSL's
default trust, so the distro's own trust and reject settings apply, and so
do its ca-certificates updates. While the store still holds any of
``COMPROMISED_ROOTS``, musegadget refuses to connect at all; for
``RETIRED_ROOTS`` it only warns.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `COMPROMISED_ROOTS` (定数) — `COMPROMISED_ROOTS = (('emSign ECC Root CA - G3', '86a1ecba089c4a8d3bbe2734c612ba341d813e043cf9e8a862cd5c57a36bbe6b', '8d417db2dd8bf5e3084d1e3f196d583849d81bdd4c00c70b9d39369e96b...`
  (name, certificate SHA-256, SubjectPublicKeyInfo SHA-256). The key hash
  also catches any reissue of the same root.

  Compromised: the private keys of eMudhra intermediates under emSign ECC
  Root CA - G3 became public (Mozilla Bug 2083449), and Comodo AAA Services
  root cross-signed those intermediates. musegadget won't connect while the
  system trust store still trusts either.
- `RETIRED_ROOTS` (定数) — `RETIRED_ROOTS = (('emSign Root CA - C1', '125609aa301da0a249b97a8239cb6a34216f44dcac9f3954b14292f2e8c8608f', 'b7408b4d2be0238ba37004dd34e276c6019bd2f24c9db7d4980f5f6c359a4bc...`
  Retired: Mozilla removed these at eMudhra's request, as part of eMudhra's
  plan to retire its dual-purpose roots (Mozilla Bugs 2018979 and 2083709),
  not because of a key compromise. Some distros' ca-certificates packages
  still ship them, so musegadget only warns while the store trusts them.
- `DISTRUSTED_ROOTS` (定数) — `DISTRUSTED_ROOTS = COMPROMISED_ROOTS + RETIRED_ROOTS`
  docstring・直前のコメントはありません。
- `distrusted_name` (関数) — `distrusted_nameder: bytes -> str | None`
  The name of the distrusted root that ``der`` is, or None.
- `FIX` (定数) — `FIX = 'update your ca-certificates package or stop trusting the root, as "Root CAs" in the musegadget README describes, then restart musegadget'`
  docstring・直前のコメントはありません。
- `RETIRED_FIX` (定数) — `RETIRED_FIX = 'to stop trusting a retired root, deselect it in the system trust store (see "Root CAs" in the musegadget README)'`
  docstring・直前のコメントはありません。
- `TrustStoreError` (クラス) — `class TrustStoreError(Exception)`
  The system trust store can't be read or still holds a compromised root.
- `check_trust_store` (関数) — `check_trust_store -> list[str] | None`
  Names of the distrusted roots in the system trust store, or None if it can't be read.

  Reads what OpenSSL uses by default: the CA file and the hash-named files
  of the CA directory (``SSL_CERT_FILE`` and ``SSL_CERT_DIR`` override
  them; ``SSL_CERT_DIR`` may list several, separated as in ``PATH``).
  Other files there, such as a distro's bundle with its own trust
  settings, are never looked up by OpenSSL, so they aren't read. A root
  counts if it's there at all, whatever trust settings it carries.
  A CA file, CA directory or hash-named file that exists but can't be read
  makes the whole store unreadable, since OpenSSL might still read what
  this can't, and so does a store URI in ``SSL_CERT_DIR`` or
  ``SSL_CERT_URI``.
- `trust_store_problem` (関数) — `trust_store_problem -> str | None`
  Why the system trust store isn't safe to use, or None if it is.

  Only an unreadable store or a compromised root is a problem; see
  ``trust_store_warning()`` for retired roots.
- `trust_store_warning` (関数) — `trust_store_warning -> str | None`
  The retired roots the system trust store still trusts, as a sentence, or None.
- `client_context` (関数) — `client_context -> ssl.SSLContext`
  The shared client context for every HTTPS and WSS connection: the system trust store.

  Raises ``TrustStoreError`` instead while ``trust_store_problem()`` finds one.
  Logs a warning, once, while ``trust_store_warning()`` finds a retired root.

<!-- /item: musegadget__tls -->

## musegadget.video_call

<!-- source: linux/src/musegadget/video_call.py -->
<!-- item: musegadget__video_call -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.video_call`

### 説明

One bounded video call: signaling over Noise, media over RTP.

The gadget asks the VM for the call's media endpoint, sends a media-only JOIN
through ``/voice/calls/join`` and then exchanges SRTP directly with that
endpoint: Opus audio both ways and Muse's H.264 video down (about 1 Mbit/s).
The JOIN carries the SRTP key, so there is no DTLS; connectivity is an ICE-lite
check over UDP, falling back to TCP. ``/voice/end-call`` ends the call.

Input and output match ``VoiceCall``: an async iterator of PCM16LE mono 24 kHz
frames and an object with nonblocking write(pcm) and flush(). The video output
takes H.264 access units through a nonblocking write_unit(bytes); see
voice_video.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `FRAME_48K_BYTES` (定数) — `FRAME_48K_BYTES = 1920`
  docstring・直前のコメントはありません。
- `FRAME_SECONDS` (定数) — `FRAME_SECONDS = 0.02`
  docstring・直前のコメントはありません。
- `WATCH_SECONDS` (定数) — `WATCH_SECONDS = 0.1`
  docstring・直前のコメントはありません。
- `ECHO_TAIL_SECONDS` (定数) — `ECHO_TAIL_SECONDS = 0.3`
  docstring・直前のコメントはありません。
- `REPLY_ACTIVITY_RMS` (定数) — `REPLY_ACTIVITY_RMS = 300`
  Muse's audio carries low-level noise between replies; only louder audio is activity.
- `CallRejected` (クラス) — `class CallRejected(ConnectionError)`
  docstring・直前のコメントはありません。
- `PAIRING_GONE` (定数) — `PAIRING_GONE = "this call's pairing is gone; nothing more is sent on it"`
  docstring・直前のコメントはありません。
- `SPEECH_RMS` (定数) — `SPEECH_RMS = 300`
  Microphone RMS that counts as speech for the idle timer, as in voice calls.
- `VideoCall` (クラス) — `class VideoCall`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__video_call -->

## musegadget.voice_audio

<!-- source: linux/src/musegadget/voice_audio.py -->
<!-- item: musegadget__voice_audio -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.voice_audio`

### 説明

WAV-first voice I/O; sounddevice/PortAudio is an optional live adapter.

### 公開シンボル

- `WavAudio` (クラス) — `class WavAudio`
  docstring・直前のコメントはありません。
- `Pcm48To24` (クラス) — `class Pcm48To24`
  Streaming 2:1 FIR decimator; independent of input chunk boundaries.
- `LiveAudio` (クラス) — `class LiveAudio`
  40 ms callback I/O with bounded capture and playback queues.

  Never schedule one asyncio callback per captured frame: that would leave
  an unbounded event-loop queue when it stalls. Capture retains only the
  newest 320 ms; a gated mic is consumed and discarded by VoiceCall.

  Native 24 kHz capture and playback share a duplex stream. Otherwise,
  capture and playback use separate streams at their probed rates, with
  FIR decimation on 48 kHz capture and linear interpolation on 48 kHz
  playback. frames() and write() always speak 24 kHz.

<!-- /item: musegadget__voice_audio -->

## musegadget.voice_call

<!-- source: linux/src/musegadget/voice_call.py -->
<!-- item: musegadget__voice_call -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.voice_call`

### 説明

One bounded, half-duplex-by-default MCU voice call over Noise.

Input is an async iterator of PCM16LE mono 24 kHz frames (up to 960 samples).
Output implements write(pcm) and flush(), both nonblocking. Buffered outputs
can return queued bytes from write() and discarded bytes from flush() for exact
flush events; None assumes immediate playback. The WAV and optional sounddevice
adapters are in voice_audio. No device commands are advertised.
An optional on_event callback receives the reply's lifecycle, transcript and
accepted audio as VoiceEvent values.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `SAMPLE_RATE` (定数) — `SAMPLE_RATE = 24000`
  docstring・直前のコメントはありません。
- `FRAME_SAMPLES` (定数) — `FRAME_SAMPLES = 960`
  docstring・直前のコメントはありません。
- `FRAME_BYTES` (定数) — `FRAME_BYTES = FRAME_SAMPLES * 2`
  docstring・直前のコメントはありません。
- `FRAME_SECONDS` (定数) — `FRAME_SECONDS = FRAME_SAMPLES / SAMPLE_RATE`
  docstring・直前のコメントはありません。
- `CATCH_UP_RATE` (定数) — `CATCH_UP_RATE = 3.0`
  A source that queues capture before the call can take it (wake-word
  admission) reports `backlog_bytes`; queued audio is sent this much faster
  than real time until the queue is down to one frame.
- `TRANSPORT_READY_TIMEOUT_S` (定数) — `TRANSPORT_READY_TIMEOUT_S = 35`
  How long a call start may take, stage by stage after the VM lookup: the
  Noise transport, then the call's own readiness. Wake word capture is
  queued for the whole start (wakeword_input sizes its queue from these).
- `READY_TIMEOUT_S` (定数) — `READY_TIMEOUT_S = 35`
  docstring・直前のコメントはありません。
- `MAX_AUDIO_BYTES` (定数) — `MAX_AUDIO_BYTES = SAMPLE_RATE * 2 * 4`
  docstring・直前のコメントはありません。
- `MAX_PLAYBACK_BYTES` (定数) — `MAX_PLAYBACK_BYTES = SAMPLE_RATE * 2 * 5`
  docstring・直前のコメントはありません。
- `MAX_HELD_TEXT_BYTES` (定数) — `MAX_HELD_TEXT_BYTES = 64 * 1024`
  Words held with an unconfirmed reply have their own budget, so observing a
  call never shrinks its held audio, and a count bound covers tiny entries.
- `MAX_HELD_ITEMS` (定数) — `MAX_HELD_ITEMS = 4096`
  docstring・直前のコメントはありません。
- `SETTLE_SECONDS` (定数) — `SETTLE_SECONDS = 0.2`
  docstring・直前のコメントはありません。
- `MAX_TRACKED_TURNS` (定数) — `MAX_TRACKED_TURNS = 64`
  docstring・直前のコメントはありません。
- `MAX_SETTLED_TURNS` (定数) — `MAX_SETTLED_TURNS = 1024`
  docstring・直前のコメントはありません。
- `END_CALL_STOP_OFFER` (定数) — `END_CALL_STOP_OFFER = {'type': 'hatch.voice.capability.offer', 'end_call_stop': 1}`
  docstring・直前のコメントはありません。
- `positive_seconds` (関数) — `positive_secondsvalue -> float`
  docstring・直前のコメントはありません。
- `audio_from_event` (関数) — `audio_from_eventevent: dict -> bytes | None`
  docstring・直前のコメントはありません。
- `pcm_rms` (関数) — `pcm_rmspcm: bytes -> float`
  docstring・直前のコメントはありません。
- `ResponseStarted` (クラス) — `class ResponseStarted`
  Muse opened a response (``response.created``).
- `TranscriptDelta` (クラス) — `class TranscriptDelta`
  More of the words Muse speaks.

  ``response_id`` is that of the latest ``ResponseStarted`` when Muse sent
  the words. Held words keep that ID. Words are dropped with the reply's
  audio, or held with it until its caller's turn confirms it.
- `TranscriptDone` (クラス) — `class TranscriptDone`
  The whole transcript of Muse's speech.

  ``response_id`` is that of the latest ``ResponseStarted`` when Muse sent
  the words. Held words keep that ID.
- `ResponseDone` (クラス) — `class ResponseDone`
  Muse closed a response. ``status`` is as reported, such as ``"completed"``
  or ``"cancelled"``, or None. Audio and held words of the response can
  still follow.
- `AudioChunk` (クラス) — `class AudioChunk`
  Reply PCM accepted for playback, delivered before the output writes it.

  ``response_id`` is the latest response when the chunk's provider audio
  stream was first heard, so a reply still playing when the next response
  opens keeps its own. ``offset`` is the number of samples delivered for
  ``response_id`` before this chunk, so ``offset / SAMPLE_RATE`` is where the
  chunk starts in that response's speech.
- `Working` (クラス) — `class Working`
  Whether Muse is working on a caller turn: one has not settled, and Muse
  is not waiting on the caller at a conversational boundary.
- `PlaybackFlushed` (クラス) — `class PlaybackFlushed`
  Delivered audio that was still queued or playing was discarded.
  ``response_ids`` names the responses it belonged to, in playback order.
- `VoiceEvent` (定数) — `VoiceEvent = Union[ResponseStarted, TranscriptDelta, TranscriptDone, ResponseDone, AudioChunk, Working, PlaybackFlushed]`
  docstring・直前のコメントはありません。
- `VoiceCall` (クラス) — `class VoiceCall`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__voice_call -->

## musegadget.voice_gate

<!-- source: linux/src/musegadget/voice_gate.py -->
<!-- item: musegadget__voice_gate -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.voice_gate`

### 説明

Provider-audio fencing after local or server-side interruption.

CAVD provider IDs, not mapper response.created IDs, identify stale PCM. A new
caller's matching turn admits its reply and later continuations. Output without
lineage after a confirmed turn is indistinguishable from that turn's continuation.
Transcript text names no provider response. It belongs to the latest
response.created and goes with the audio of the providers first heard since: it
plays while any of them plays, waits while one waits, and is dropped once all of
them are. Before that response has audio, words get the verdict a new provider
ID would. Each response.created starts a new group, even if its ID repeats or
is missing. Held words keep that group when the next response.created arrives.
A replacement drops them only once their group has providers and all are stale.
After an interruption, words stay dropped until the next response.created.

### 公開シンボル

- `MAX_IDS` (定数) — `MAX_IDS = 128`
  docstring・直前のコメントはありません。
- `identifier` (関数) — `identifiervalue`
  docstring・直前のコメントはありません。
- `provider_id` (関数) — `provider_idevent`
  docstring・直前のコメントはありません。
- `ReplyGate` (クラス) — `class ReplyGate`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__voice_gate -->

## musegadget.voice_video

<!-- source: linux/src/musegadget/voice_video.py -->
<!-- item: musegadget__voice_video -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.voice_video`

### 説明

Outputs for Muse's video: H.264 files, pipes and players.

A video call delivers H.264 access units (Annex-B, each starting with a start
code). ``VideoStream`` writes them from a worker thread, so a slow file, pipe
or player never blocks the call. When it falls behind it drops whole units and
then skips ahead to the next keyframe, so the decoder never sees a broken
reference chain; ``needs_keyframe`` tells the call to ask Muse for one.
``VideoPlayer`` feeds the stream to mpv, ffplay or any command that reads raw
H.264 on standard input.

### 公開シンボル

- `log` (定数) — `log = logging.getLogger(__name__)`
  docstring・直前のコメントはありません。
- `VIDEO_FPS` (定数) — `VIDEO_FPS = 25`
  docstring・直前のコメントはありません。
- `is_keyframe` (関数) — `is_keyframeunit: bytes -> bool`
  docstring・直前のコメントはありません。
- `VideoStream` (クラス) — `class VideoStream`
  Writes H.264 access units to a binary file descriptor from a worker thread.

  ``write_unit`` never blocks. After a write error (a closed player, a full
  disk) ``error`` keeps the exception and ``write_unit`` raises it.
- `player_command` (関数) — `player_commandname: str='auto' -> list`
  The command line that shows raw H.264 from standard input.

  ffplay probes as little as possible so the first frame shows at once. It
  must not use "-fflags nobuffer": that discards the packets read while
  probing, which hold the stream's parameter sets and its only keyframe.
- `VideoPlayer` (クラス) — `class VideoPlayer`
  Runs a player that reads raw H.264 on standard input and streams units to it.
- `VideoOutputs` (クラス) — `class VideoOutputs`
  Sends every unit to several outputs.

  An output that raises stops receiving units (it is closed with the rest at
  the end of the call); the others keep going.
  ``write_unit`` raises only when no output is left.

<!-- /item: musegadget__voice_video -->

## musegadget.wakeword

<!-- source: linux/src/musegadget/wakeword.py -->
<!-- item: musegadget__wakeword -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.wakeword`

### 説明

Optional local Hey Muse detector: the native runner the ESP32 firmware uses.

feed() consumes 16 kHz mono signed-16-bit little-endian PCM, including split
samples, and reports any wake while consuming the entire chunk. The work is
done by libmuse_wakeword.so (linux/wakeword/build.sh): TensorFlow Lite Micro's
microfrontend, the int8 model through ExecuTorch's ESP-NN delegate, and the
detector, compiled from esp32/components/muse_wakeword. No Python packages,
threads or network: importing this module loads nothing; construction loads
the library.

### 公開シンボル

- `WakeWordUnavailableError` (クラス) — `class WakeWordUnavailableError(RuntimeError)`
  The native library or the requested model is unavailable.
- `ResearchWakeWordWarning` (クラス) — `class ResearchWakeWordWarning(UserWarning)`
  The bundled model was trained and measured on synthetic voices only.
- `WakeWordDetector` (クラス) — `class WakeWordDetector`
  One serialized PCM stream: a native runner with its own state.
- `Resampler24To16` (クラス) — `class Resampler24To16`
  Streaming 2:3 resampler from the native library; chunk-independent.

<!-- /item: musegadget__wakeword -->

## musegadget.wakeword_check

<!-- source: linux/src/musegadget/wakeword_check.py -->
<!-- item: musegadget__wakeword_check -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.wakeword_check`

### 説明

Check the native Hey Muse library without opening a microphone.

Runs the runner on self-made test signals (silence and tones, no
recordings), in different chunk sizes and across a reset, and checks that it
answers identically each time. Numerical consistency is not wake-word
acoustic accuracy.

### 公開シンボル

- `CompatibilityError` (クラス) — `class CompatibilityError(RuntimeError)`
  The native library or the audio prerequisites failed a check.
- `audio_prerequisites` (関数) — `audio_prerequisites -> dict`
  docstring・直前のコメントはありません。
- `check` (関数) — `check*, check_audio=False -> dict`
  docstring・直前のコメントはありません。
- `main` (関数) — `mainargv=None -> int`
  docstring・直前のコメントはありません。

<!-- /item: musegadget__wakeword_check -->

## musegadget.wakeword_input

<!-- source: linux/src/musegadget/wakeword_input.py -->
<!-- item: musegadget__wakeword_input -->

**分類:** Linux SDK 実装モジュール

### 書式

`musegadget.wakeword_input`

### 説明

Local wake-word admission in front of the existing 24 kHz voice call.

Only the detector sees waiting audio. The voice call gets bounded pre-roll and
subsequent capture, at the original sample rate, after a detection. The detector
is paused for the entire call, including playback and remote input holds.

### 公開シンボル

- `PREROLL_SECONDS` (定数) — `PREROLL_SECONDS = 1`
  docstring・直前のコメントはありません。
- `PREROLL_BYTES` (定数) — `PREROLL_BYTES = SAMPLE_RATE * 2 * PREROLL_SECONDS`
  docstring・直前のコメントはありません。
- `STARTUP_SECONDS` (定数) — `STARTUP_SECONDS = PREROLL_SECONDS + FETCH_TIMEOUT_S + TRANSPORT_READY_TIMEOUT_S + READY_TIMEOUT_S + 5`
  Capture queued from the wake until the call reads it: the pre-roll plus
  a start that takes every stage's full limit, and a little slack.
- `MAX_BUFFER_BYTES` (定数) — `MAX_BUFFER_BYTES = SAMPLE_RATE * 2 * STARTUP_SECONDS`
  docstring・直前のコメントはありません。
- `WakeWordBacklogError` (クラス) — `class WakeWordBacklogError(BufferError)`
  Live capture outran the call; its queued audio would have been truncated.
- `Pcm24To16` (クラス) — `class Pcm24To16`
  Streaming 2:3 FIR resampler; independent of input chunk boundaries.
- `WakeWordInput` (クラス) — `class WakeWordInput`
  Own one capture iterator and a detector for local activation of one call.

  The caller owns the detector and audio device. Always await ``aclose`` before
  starting another listener. EOF without a wake returns False from ``wait``;
  detector/capture failures propagate rather than admitting an unguarded call.

<!-- /item: musegadget__wakeword_input -->

