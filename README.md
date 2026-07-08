# acled-client

[ACLED API](https://acleddata.com/api-documentation/getting-started) 用の最小限のPython OAuthクライアント。

## Install

```bash
pip install git+https://github.com/aray-99/acled-client
```

## Usage

認証情報は環境変数 `ACLED_USERNAME` / `ACLED_PASSWORD` から読み込みます。

```python
from acled_client import AcledClient

client = AcledClient()
data = client.read(country="Japan", year=2024, limit=10)
print(data["data"])
```

`403 Access denied` が出る場合は [TROUBLESHOOTING.md](TROUBLESHOOTING.md) を参照してください。
