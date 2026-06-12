# Flask Health API

一个简单的 Flask 健康检查服务，提供 Ping 和 Health 端点。

## 安装

确保您已安装 Python 3.10 或更高版本。

1. 克隆或下载本项目。
2. 进入项目目录。
3. 创建虚拟环境（推荐）：
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate  # Windows
   ```
4. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

## 运行

```bash
python app.py
```

服务启动后，默认监听 `http://0.0.0.0:5000`。

## 测试

使用 pytest 运行测试：

```bash
pytest -v
```

测试覆盖 `/ping` 返回 200 和 'pong'，`/health` 返回 200 和包含 'status' 及 'timestamp' 的 JSON。

## 端点说明

- `GET /ping`：返回文本 `pong`，状态码 200。
- `GET /health`：返回 JSON 对象，包含 `status`（字符串）和 `timestamp`（ISO 8601 UTC 时间戳），状态码 200。

## 示例

### Ping
```bash
curl http://localhost:5000/ping
# pong
```

### Health
```bash
curl http://localhost:5000/health
# {"status":"healthy","timestamp":"2023-12-01T12:34:56.789Z"}
```
