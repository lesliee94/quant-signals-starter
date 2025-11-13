# Quant Signals Starter

Quant Signals Starter 提供一个基于 Python 3.11 的最小可运行样板，用于在本地数据上开发、回测并可视化「SMA 交叉 + RSI 过滤」策略。项目包含 Streamlit UI、回测脚本、测试、CI 与容器配置，方便快速迭代或部署。

## 快速开始

```bash
# 1. 安装依赖（建议使用虚拟环境）
python3.11 -m venv .venv && source .venv/bin/activate
pip install -U pip
pip install -e .[dev]

# 2. 运行回测（命令行，可自定义参数）
python -m app.backtester --csv data/sample.csv --short 20 --long 50 --rsi 70

# 3. 启动 Streamlit GUI
make run
```

## 项目结构

```
.
├── data/sample.csv         # 仿真 OHLCV 样本（< 2000 行）
├── outputs/                # 报告与图表输出目录
├── src/app/                # 策略、回测、报告模块
├── tests/                  # pytest 覆盖策略和回测
├── streamlit_app.py        # Streamlit 入口
├── pyproject.toml          # 依赖与 Ruff 配置
├── Makefile                # run/lint/test/format 常用命令
├── Dockerfile              # 容器化运行入口
└── .github/workflows/ci.yml# CI：ruff + pytest
```

## 核心功能

1. **策略**：短/长周期 SMA 交叉，附加 RSI 阈值过滤（参数可自定义）。
2. **回测**：基于 `backtesting` 库对 `data/sample.csv` 运行，输出收益、回撤、夏普比率与交易次数。
3. **报告**：自动在 `outputs/` 保存权益曲线图，并在 Streamlit 中展示，可侧栏调参。

## Makefile 命令

```bash
make run      # streamlit run streamlit_app.py
make lint     # ruff check .
make format   # ruff format .
make test     # pytest
```

## 测试与 CI

- `pytest`：覆盖策略方向判断与回测指标字段校验。
- `.github/workflows/ci.yml`：Python 3.11 环境下执行 `make lint` 与 `make test`，确保代码质量。

## 预期输出（占位）

![Sample Output](docs/sample-output.png)

> 将运行后的 Streamlit 或报告截图替换上述占位图片，以便在 README 中展示成果。

## 数据说明

`data/sample.csv` 为本地生成的仿真 OHLCV 数据（约 800 行），避免外部 API 依赖，可直接用于示例回测。

## 故障排查

- 若 Streamlit 无法找到模块，请确认已激活虚拟环境并在仓库根目录运行，或设置 `PYTHONPATH=src`。
- Matplotlib 首次运行可能会创建缓存目录，必要时可将 `MPLCONFIGDIR` 指向可写路径。
