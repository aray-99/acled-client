# Troubleshooting

## OAuthフロー(参考)

- トークン取得: `POST https://acleddata.com/oauth/token`
  (`Content-Type: application/x-www-form-urlencoded`)
  body: `username`, `password`, `grant_type=password`, `client_id=acled`, `scope=authenticated`
  → `access_token`(24時間)と`refresh_token`(14日間)が返る。
- データ取得: `GET https://acleddata.com/api/acled/read` に
  `Authorization: Bearer <access_token>` を付けてリクエスト。

## 403 "Access denied" が出るがトークンは正常に取れる場合

OAuthのトークン取得に成功する = APIを読める、ではない。認証(Authentication)と
認可(Authorization)は別で、新規作成したmyACLEDアカウントにはデフォルトで
API読み取り権限が付いていない。

**症状:**
- `/oauth/token` は200で正常な`access_token`を返す
- `/api/acled/read` は、公式ドキュメントのサンプル通りのリクエストでも
  `403 {"message":"Access denied"}`
- ブラウザでログイン済みCookieのまま同じURLを直接開いても同じ403になる
  (= クライアント実装のバグではなく、アカウント権限の問題と確認できる)

**対処法:**
[https://acleddata.com/about/contact](https://acleddata.com/about/contact) の
問い合わせフォームから、Type of inquiry: `API & data access` を選び、
登録メールアドレスとこの症状(トークン取得はできるがread APIが403になる)を伝える。
サポート側で手動でアカウントのアクセスレベルを上げてもらえる
(2026-07-07にアカウント作成 → 2026-07-08に"Research access"へ更新してもらい解決)。

権限アップグレード直後はまだ403が続くことがある(反映に少しタイムラグがある)。
その場合はしばらく待ってから、新しくトークンを取り直して再試行する。

## アクセスレベルについて(サポート回答より, 2026-07時点)

"Research access"(学術/研究目的で申請すると付与される無償ティア)には以下が含まれる:

- 週次集計データ(country/administration/event/subevent type別)へのリアルタイム・無制限アクセス
- イベント単位の生データへの無制限アクセス。ただし**直近12ヶ月分は対象外**(エンバーゴ)
- 方法論ドキュメント、公開レポート/ブリーフ/Q&A/ウェビナー
- Conflict Index, CAST Early Warning, Explorerなどのツール

直近12ヶ月のイベント単位データが必要な場合は、このティアでは取得できない
(別の有償/制限付きティアの可能性がある)。
