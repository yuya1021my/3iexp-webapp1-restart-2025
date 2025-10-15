-- posts テーブルがなければ作成（再実行安全）
CREATE TABLE IF NOT EXISTS posts (
  id         SERIAL PRIMARY KEY,
  posttime   TIMESTAMP NOT NULL DEFAULT now(),
  nickname   VARCHAR(50) NOT NULL,
  postmessage TEXT NOT NULL
);

-- 初期データ（重複回避のため id を固定し ON CONFLICT）
INSERT INTO posts (id, posttime, nickname, postmessage) VALUES
  (1, '2020-09-01 09:00:00', 'foo', 'this is test message 1.'),
  (2, '2021-10-30 10:00:00', 'bar', 'this is test message 2.'),
  (3, '2021-12-31 11:00:00', 'bar', 'this is test message 3.'),
  (4, '2022-07-01 12:00:00', 'foo', 'this is test message 4.'),
  (5, '2022-08-01 09:00:00', 'baz', 'this is test message 5.')
ON CONFLICT (id) DO NOTHING;