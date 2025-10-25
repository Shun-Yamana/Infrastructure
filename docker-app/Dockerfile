# 1. ベースとなるイメージ（OS+Python）を指定
FROM python:3.9-slim

# 2. コンテナ内の作業ディレクトリを指定
WORKDIR /app

# 3. 必要なライブラリを先にインストール
COPY requirements.txt .
RUN pip install -r requirements.txt

# 4. アプリケーションのコードをコピー
COPY app.py .

# 5. コンテナがリッスンするポートを指定（ドキュメント用）
EXPOSE 8080

# 6. コンテナ起動時に実行するコマンド
CMD ["flask", "run", "--host=0.0.0.0", "--port=8080"]
