![Python](https://img.shields.io/badge/Python-3.12+-blue)
![Tests](https://img.shields.io/badge/Tests-23%20Passed-brightgreen)
![Binance](https://img.shields.io/badge/Binance-Futures%20Testnet-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

# 🤖 Binance Futures Testnet Trading Bot

A production-oriented command-line trading bot for the **Binance Futures Testnet**, built with Python.
Clean layered architecture, a Rich terminal UI, full input validation, rotating structured logs, and a 23-test suite.

> ⚠️ **Testnet only.** All orders are placed on the Binance Futures Testnet. No real funds are ever at risk.

---

## 📑 Table of Contents

1. [Project Overview](#-project-overview)
2. [Features](#-features)
3. [Architecture](#-architecture)
4. [Project Structure](#-project-structure)
5. [Installation](#-installation)
6. [Environment Setup](#-environment-setup)
7. [Usage Examples](#-usage-examples)
8. [Dry Run Mode](#-dry-run-mode)
9. [Connection Test](#-connection-test)
10. [Account Information](#-account-information)
11. [Testing](#-testing)
12. [Logging](#-logging)
13. [Design Decisions](#-design-decisions)
14. [Future Improvements](#-future-improvements)

---

## 📌 Project Overview

This bot provides a fully functional terminal interface to the Binance Futures Testnet API.
It is written to production standards with a strict separation between the CLI layer, business logic, and exchange communication — making it straightforward to extend, test, and maintain.

## 🎯 Why This Project?

This project was built as a production-oriented implementation of a Binance Futures Testnet trading bot. Beyond simply placing orders, the focus was on software engineering best practices:

* Clean layered architecture
* Strong validation and error handling
* Structured logging
* Automated testing
* Secure credential management
* User-friendly CLI experience

The goal was to build something that resembles a maintainable trading application rather than a one-off scripting solution.


**Tech stack:** Python 3.12+ · [python-binance](https://github.com/sammchardy/python-binance) · [Typer](https://typer.tiangolo.com) · [Rich](https://github.com/Textualize/rich) · [python-dotenv](https://github.com/theskumar/python-dotenv) · [pytest](https://pytest.org)

---

## ✨ Features

| Feature | Description |
|---|---|
| 📈 **Market Orders** | Execute immediately at the best available market price |
| 📋 **Limit Orders** | Place resting orders at a specified price |
| 🛑 **Stop-Limit Orders** | Trigger a limit order when a stop price is reached |
| 🔁 **BUY / SELL** | Full directional support for both sides |
| 🖥️ **Rich CLI** | Coloured tables, panels, and structured terminal output |
| 🧪 **Dry Run Mode** | Validate all inputs without touching the Binance API |
| 🔌 **Connection Test** | Ping the testnet and verify credentials in one command |
| 👤 **Account Info** | Display wallet, margin, and unrealised P&L at a glance |
| ✅ **Input Validation** | Every parameter validated before reaching the API |
| 📝 **Structured Logging** | Rotating log files with timestamped console mirroring |
| 🧾 **Unit Tests** | 23 passing tests covering all validation logic |
| 🔑 **Secure Credentials** | API keys loaded from `.env` via `python-dotenv` |

---
## 📸 Screenshots

### CLI Help
![CLI Help](assets/help.png)

### Connection Test
![Connection Test](assets/connection_test.png)

### Dry Run Validation
![Dry Run](assets/dry_run.png)

### Account Information
![Account Info](assets/account_info.png)

### Successful Market Order
![Market Order](assets/market_order_success_1.png)
![Market Order Response](assets/market_order_success_2.png)

### Successful Limit Order
![Limit Order](assets/limit_order_success_1.png)
![Limit Order Response](assets/limit_order_success_2.png)

## 🏗 Architecture

```
┌─────────────────────────────────┐
│          cli.py                 │  Typer commands · Rich UI · user feedback
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│       OrderManager              │  Input validation · order routing
│       bot/orders.py             │
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│    BinanceFuturesClient         │  python-binance wrapper · error handling
│    bot/client.py                │
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│   Binance Futures Testnet       │  REST API · testnet.binancefuture.com
└─────────────────────────────────┘
```

**Request lifecycle for a placed order:**

```
User Input
  └─► CLI validates order type & required flags
        └─► OrderManager runs full parameter validation
              └─► BinanceFuturesClient sends request to Binance
                    └─► Response rendered as Rich table + panel
```

---

## 📁 Project Structure

```
binance-futures-bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # BinanceFuturesClient — Testnet API wrapper
│   ├── config.py          # BinanceConfig dataclass + .env credential loader
│   ├── exceptions.py      # Custom exception hierarchy
│   ├── logging_config.py  # Rotating file + console logging setup
│   ├── orders.py          # OrderManager — order orchestration layer
│   └── validators.py      # Pure stateless validation functions
│
├── sample_logs/
│   ├── connection_test.log
│   ├── market_order.log
│   └── limit_order.log
│
├── tests/
│   └── test_validators.py # 23 unit tests for all validator functions
│
├── logs/
│   └── trading_bot.log    # Auto-created on first run (git-ignored)
│
├── cli.py                 # Typer + Rich CLI entry point
├── .env                   # API credentials  ← never commit this
├── .env.example           # Credential template for new contributors
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Dhaval-code17/binance-futures-testnet-trading-bot.git
cd binance-futures-bot
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Setup

### 1. Copy the credentials template

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

### 2. Fill in your Testnet API keys

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_SECRET_KEY=your_testnet_secret_key_here
```

> **How to get Testnet credentials:**
> 1. Visit [testnet.binancefuture.com](https://testnet.binancefuture.com)
> 2. Sign in with your GitHub account
> 3. Click **API Key** in the top navigation and generate a key pair

---

## 💻 Usage Examples

### View all available commands

```bash
python cli.py --help
```

```
 Usage: trading-bot [OPTIONS] COMMAND [ARGS]...

 Binance Futures Testnet — CLI Trading Interface

╭─ Commands ──────────────────────────────────────────────────────╮
│  account-info     Display account balance information.           │
│  place-order      Place a MARKET, LIMIT, or STOP_LIMIT order.   │
│  test-connection  Test connectivity to the Futures Testnet.      │
╰─────────────────────────────────────────────────────────────────╯
```

---

### Market Order

```bash
python cli.py place-order \
  --symbol BTCUSDT \
  --side   BUY \
  --type   MARKET \
  --quantity 0.01
```

### Limit Order

```bash
python cli.py place-order \
  --symbol   BTCUSDT \
  --side     SELL \
  --type     LIMIT \
  --quantity 0.01 \
  --price    60000
```

### Stop-Limit Order

```bash
python cli.py place-order \
  --symbol     BTCUSDT \
  --side       BUY \
  --type       STOP_LIMIT \
  --quantity   0.01 \
  --price      30500 \
  --stop-price 30000
```

**Example order response:**

```
╭──────────────────────────────────────────────────────────╮
│                  📊  Order Response Details               │
├─────────────────────────┬────────────────────────────────┤
│ Field                   │ Value                          │
├─────────────────────────┼────────────────────────────────┤
│ Order ID                │ 14492740515                    │
│ Symbol                  │ BTCUSDT                        │
│ Side                    │ BUY                            │
│ Type                    │ LIMIT                          │
│ Orig. Quantity          │ 0.01                           │
│ Price                   │ 60000.0                        │
│ Status                  │ NEW                            │
│ Time In Force           │ GTC                            │
╰─────────────────────────┴────────────────────────────────╯

╭──────────────────────────────────────────────────────────╮
│  ✅  Success                                              │
│  Order placed successfully!                               │
│  Order ID : 14492740515                                   │
│  Status   : NEW                                           │
│  Symbol   : BTCUSDT                                       │
╰──────────────────────────────────────────────────────────╯
```

---

## 🧪 Dry Run Mode

Add `--dry-run` to any `place-order` call to validate all inputs **without sending anything to Binance**.
The full validation pipeline runs and the request summary is displayed — but no API call is ever made.

```bash
python cli.py place-order \
  --symbol   BTCUSDT \
  --side     BUY \
  --type     LIMIT \
  --quantity 0.01 \
  --price    30000 \
  --dry-run
```

**Success — all inputs valid:**

```
╭─────────────────────────────────────────────╮
│  ✅  Dry Run Successful                      │
│  Inputs validated successfully.              │
│  No order was sent to Binance.               │
│  Dry run completed successfully.             │
╰─────────────────────────────────────────────╯
```

**Failure — invalid side:**

```bash
python cli.py place-order \
  --symbol BTCUSDT --side LONG --type MARKET --quantity 0.01 --dry-run
```

```
╭──────────────────────────────────────────────────────────╮
│  ❌  Dry Run Failed — Invalid Input                       │
│  Validation Error: Invalid side 'LONG'.                   │
│  Must be one of: BUY, SELL.                               │
╰──────────────────────────────────────────────────────────╯
```

---

## 🔌 Connection Test

Verify your credentials and network connectivity in one command.

```bash
python cli.py test-connection
```

**Success:**

```
╭──────────────────────────────────────────────╮
│  ✅  Connection Successful                    │
│  Connected to Binance Futures Testnet.        │
╰──────────────────────────────────────────────╯
```

**Failure:**

```
╭──────────────────────────────────────────────╮
│  ❌  Connection Failed                        │
│  Could not connect to Binance Futures         │
│  Testnet.                                     │
╰──────────────────────────────────────────────╯
```

---

## 👤 Account Information

Retrieve and display your Testnet account balances in a formatted table.

```bash
python cli.py account-info
```

```
╭─────────────────────────────────────────────────────────────╮
│            💰  Futures Testnet Account Overview              │
├──────────────────────────┬──────────────────────────────────┤
│ Field                    │ Value (USDT)                     │
├──────────────────────────┼──────────────────────────────────┤
│ Wallet Balance           │ 9997.34812510                    │
│ Available Balance        │ 9975.82100000                    │
│ Margin Balance           │ 10009.64812510                   │
│ Unrealized Profit        │ 12.30000000                      │
╰──────────────────────────┴──────────────────────────────────╯
```

---

## 🧾 Testing

Run the full test suite:

```bash
python -m pytest tests/ -v
```

Expected output:

```
tests/test_validators.py::TestValidateSide::test_valid_buy                    PASSED
tests/test_validators.py::TestValidateSide::test_valid_sell                   PASSED
tests/test_validators.py::TestValidateSide::test_lowercase_accepted           PASSED
tests/test_validators.py::TestValidateSide::test_invalid_side_raises          PASSED
tests/test_validators.py::TestValidateSide::test_empty_string_raises          PASSED
tests/test_validators.py::TestValidateQuantity::test_valid_integer_quantity   PASSED
tests/test_validators.py::TestValidateQuantity::test_valid_float_quantity     PASSED
tests/test_validators.py::TestValidateQuantity::test_negative_quantity_raises PASSED
tests/test_validators.py::TestValidateQuantity::test_zero_quantity_raises     PASSED
tests/test_validators.py::TestValidateQuantity::test_boolean_rejected         PASSED
tests/test_validators.py::TestValidateQuantity::test_string_rejected          PASSED
tests/test_validators.py::TestValidatePrice::test_valid_price                 PASSED
tests/test_validators.py::TestValidatePrice::test_valid_float_price           PASSED
tests/test_validators.py::TestValidatePrice::test_zero_price_raises           PASSED
tests/test_validators.py::TestValidatePrice::test_negative_price_raises       PASSED
tests/test_validators.py::TestValidatePrice::test_boolean_rejected            PASSED
tests/test_validators.py::TestValidatePrice::test_string_rejected             PASSED
tests/test_validators.py::TestValidateSymbol::test_valid_symbol               PASSED
tests/test_validators.py::TestValidateSymbol::test_lowercase_symbol_normalised PASSED
tests/test_validators.py::TestValidateSymbol::test_whitespace_stripped        PASSED
tests/test_validators.py::TestValidateSymbol::test_empty_string_raises        PASSED
tests/test_validators.py::TestValidateSymbol::test_whitespace_only_raises     PASSED
tests/test_validators.py::TestValidateSymbol::test_non_string_raises          PASSED

========================= 23 passed in 0.12s =========================
```

---

## 📝 Logging

All activity is logged automatically to `logs/trading_bot.log` and echoed to the console.
The `logs/` directory is created on first run.

**Format:**

```
2026-06-08 16:04:05 - INFO     - client  - BinanceFuturesClient initialised — connected to Futures Testnet.
2026-06-08 16:04:05 - INFO     - orders  - OrderManager → MARKET order requested: symbol=BTCUSDT side=BUY quantity=0.001
2026-06-08 16:04:05 - INFO     - orders  - Validation passed. Forwarding MARKET order to client.
2026-06-08 16:04:06 - INFO     - client  - MARKET order placed successfully. orderId=14492630614 status=NEW
2026-06-08 16:06:24 - INFO     - orders  - LIMIT order confirmed: orderId=14492740515 status=NEW
```

**Rotation policy:** files rotate at **5 MB**, retaining **5 backups**
(`trading_bot.log` → `trading_bot.log.1` … `trading_bot.log.5`).

---

## 🧠 Design Decisions

**Layered architecture**
CLI, business logic, and exchange communication are kept in separate layers.
Each layer depends only on the one directly below it, making every component independently testable and replaceable.

**Dry-run mode**
Added to allow safe validation of order parameters without ever touching the exchange.
Useful for CI checks, parameter testing, and onboarding new users.

**Custom exception hierarchy**
`ConfigurationError`, `ValidationError`, `BinanceAPIError`, and `OrderPlacementError` each map to a specific failure domain.
This makes `except` clauses precise and avoids swallowing unrelated errors.

**Environment variables for credentials**
API keys are loaded from `.env` via `python-dotenv` and stored in a frozen `BinanceConfig` dataclass.
They are never hardcoded or logged.

**Automated unit tests**
The validator layer is fully unit-tested with 23 cases covering valid inputs, boundary conditions, wrong types, and empty values.
Tests run in milliseconds with no network dependency.

**Rich for the CLI**
Plain `print` output is hard to scan at a glance. Rich tables and panels make the request summary, response details, and success/error states immediately readable, reducing operator error.

---

## 🔮 Future Improvements

- [ ] `list-open-orders` command — view and filter active positions
- [ ] `cancel-order` command — cancel by order ID or symbol
- [ ] WebSocket price feed — real-time market data without polling
- [ ] Take-profit and trailing-stop order types
- [ ] Persistent order history stored in SQLite
- [ ] Portfolio P&L summary with entry/exit tracking
- [ ] Docker image for isolated, reproducible deployments
- [ ] GitHub Actions CI pipeline for automated testing on every push
- [ ] Live mainnet mode with explicit `--live` flag and confirmation prompt

---

## ⚠️ Disclaimer

This project is intended for **educational and development purposes only**.
It operates exclusively on the Binance Futures **Testnet**.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
