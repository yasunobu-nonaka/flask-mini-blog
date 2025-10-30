from app import create_app

# アプリケーションのインスタンスを作成
app = create_app()

if __name__ == '__main__':
    # 開発サーバーを起動
    # debug=Trueでデバッグモードを有効化
    # - コード変更時に自動リロード
    # - エラー時に詳細なトレースバックを表示
    # 本番環境では必ずdebug=Falseにすること
    app.run(debug=True, host='0.0.0.0', port=5000)

