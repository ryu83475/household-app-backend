# 家計簿アプリ | Household App Backend

日々の収入と支出を管理する家計簿Webアプリケーションのバックエンドです。

Django REST Frameworkを使用してREST APIを構築し、Reactで実装されたフロントエンドと連携します。

## ローカル環境での起動方法

### 必要な環境

- Python 3.13.13
- pip
- Git

### 1. リポジトリの取得

```bash
git clone https://github.com/ryu83475/household-app-backend.git
cd household-app-backend
```

### 2. 仮想環境の構築

```bash
# 仮想環境を作成
python3 -m venv env

# 仮想環境を有効化（macOS / Linux）
source env/bin/activate
```

Windowsの場合：

```powershell
env\Scripts\activate
```

### 3. 依存ライブラリのインストール

```bash
pip install -r requirements.txt
```

### 4. 環境変数の設定

```bash
cp .env.example .env.local
```

必要に応じて環境変数を編集してください。

### 5. データベースの構築

```bash
python manage.py migrate
```

### 6. 管理者ユーザーの作成（任意）

```bash
python manage.py createsuperuser
```

### 7. 開発サーバーの起動

```bash
python manage.py runserver 127.0.0.1:8000
```

バックエンドの起動URL：

http://localhost:8000

Django管理画面：

http://localhost:8000/admin/

### 8. フロントエンドの起動

別のターミナルを開き、以下のリポジトリのREADME.mdに従ってフロントエンドを起動してください。

https://github.com/ryu83475/household-app-frontend

## 主な機能

- ユーザー登録
- ユーザー認証
- 収入・支出の取得
- 収入・支出の登録
- 収入・支出の編集
- 収入・支出の削除

## 使用技術

### バックエンド

- Python
- Django
- Django REST Framework
- SQLite

### フロントエンド

- React
- TypeScript
- Vite
- Material UI

### インフラ（本番環境の構成予定）

- Raspberry Pi
- Nginx
- Gunicorn
- systemd
- Let's Encrypt

## システム構成

フロントエンドとバックエンドを分離した構成を採用しています。

ReactからREST APIを通じてDjangoと通信し、SQLiteでデータを管理します。

## コマンド一覧

| コマンド                           | 内容                           |
| ---------------------------------- | ------------------------------ |
| `python manage.py runserver`       | 開発サーバーの起動             |
| `python manage.py makemigrations`  | マイグレーションファイルの生成 |
| `python manage.py migrate`         | データベースへの変更の適用     |
| `python manage.py createsuperuser` | 管理者ユーザーの作成           |
| `python manage.py check`           | Djangoの設定チェック           |
| `python manage.py test`            | テストの実行                   |

## デプロイ

本番環境ではRaspberry Pi上でGunicornを使用してDjangoを稼働させる構成を予定しています。

Gunicornのプロセスはsystemdで管理し、Nginxをリバースプロキシとして使用します。また、Let's EncryptによるHTTPS通信に対応する予定です。
