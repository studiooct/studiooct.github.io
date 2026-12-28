"""냥아치 페이지(nyangachi/index.html)의 소식과 공식 채널 글(네 언어).

소식(NEWS)은 갈아 끼우기 쉬운 칸이다. 새 소식이 생기면 NEWS 맨 앞에 한 줄 더하고 오래된 것을 지운다(두 칸만 보인다).
  예: 다음 빌드가 스토어에 나온 뒤 "환영 보따리" 소식으로 바꾼다. 빌드가 켜지기 전엔 넣지 않는다.
공식 채널(CHANNELS)은 주소가 None 이면 단추를 그리지 않는다.
쿠폰 칸 글은 coupon_nyang.C 의 title·intro 를 같이 쓴다.
"""

# (아이콘 img/nyang/ic-*.png, 주소(언어판 안 상대), 제목, 한 줄)
NEWS = {
    "ko": [("flag", "nyangachi/", "1.5.0 업데이트", "새 나라 브라질 · 인도네시아(12곳 360스테이지), 새 무술 징가 · 실랏 가위걸기, 성장 밸런스 개편"),
           ("flag", "nyangachi/", "1.2.5 일본 편", "후쿠오카부터 도쿄까지, 새 동네 다섯 곳 150스테이지"),
           ("bundle", "nyangachi/", "1.2.0 출시 기념 환영 보따리", "7일 동안 무료 뽑기권 1,113장을 받아요. 서울 1-10을 깨면 열려요."),
           ("claw", "nyangachi/", "장비 대개편", "장비가 일곱 등급으로 바뀌고, 착용 장비 등급에 따라 오오라가 생겨요."),
           ("flag", "nyangachi/", "1.1.0 대만 편", "타이베이부터 가오슝까지 다섯 곳 150스테이지와 새 동료 다섯이 생겼어요."),
           ("trophy", None, "게임 센터 순위표", "1.1.1 업데이트로 최고 스테이지와 주간 레이드 순위를 게임 센터에서 겨뤄요.")],
    "en": [("flag", "nyangachi/", "Version 1.5.0", "Brazil and Indonesia open (12 new regions, 360 stages), new moves Ginga and Silat Scissor Sweep, and a growth rebalance"),
           ("flag", "nyangachi/", "1.2.5: Japan Chapter", "Five new towns from Fukuoka to Tokyo, 150 stages"),
           ("bundle", "nyangachi/", "1.2.0: Launch Welcome Bundles", "1,113 free Pull Tickets over 7 days. Clear Seoul 1-10 to unlock."),
           ("claw", "nyangachi/", "Gear overhaul", "Gear has 7 grades. Rare gear or better gives your cat an aura."),
           ("flag", "nyangachi/", "1.1.0: Taiwan Chapter", "Five places from Taipei to Kaohsiung, 150 stages and five new crew members."),
           ("trophy", None, "Game Center leaderboards", "New in 1.1.1: compete for the top spots in Highest Stage and Weekly Raid on Game Center.")],
    "ja": [("flag", "nyangachi/", "1.5.0アップデート", "新しい国ブラジル・インドネシア（12エリア・360ステージ）、新しい武術ジンガ・シラット・はさみ掛け、成長バランスの見直し"),
           ("flag", "nyangachi/", "1.2.5 日本編", "福岡から東京まで、新しい町5か所・150ステージ"),
           ("bundle", "nyangachi/", "1.2.0 リリース記念ウェルカム風呂敷", "7日間でガチャ券1,113枚プレゼント。ソウル1-10クリアで解放。"),
           ("claw", "nyangachi/", "装備リニューアル", "装備が7つの等級に分かれ、身につけた装備の等級に応じてネコがオーラをまといます。"),
           ("flag", "nyangachi/", "1.1.0 台湾編", "台北から高雄まで、5つのエリアに150ステージ！新しい仲間も5匹登場。"),
           ("trophy", None, "Game Centerランキング", "1.1.1アップデートで、最高ステージと週間レイドの順位をGame Centerで競えるようになりました。")],
    "zh-tw": [("flag", "nyangachi/", "1.5.0 更新", "新國家巴西・印尼（12 個地方、360 個關卡）、新武術金加・席拉特剪刀絆、成長平衡調整"),
              ("flag", "nyangachi/", "1.2.5 日本篇", "從福岡到東京，新增五個地方、150 個關卡"),
              ("bundle", "nyangachi/", "1.2.0 上市紀念歡迎包袱", "7 天免費送 1,113 張轉蛋券，通關首爾 1-10 後解鎖。"),
              ("claw", "nyangachi/", "裝備大改版", "裝備改為七個等級，貓咪會依照身上裝備的等級散發氣場。"),
              ("flag", "nyangachi/", "1.1.0 台灣篇", "從台北到高雄共五個地方、150 個關卡，還有五位新夥伴。"),
              ("trophy", None, "Game Center 排行榜", "1.1.1 更新後，可以在 Game Center 比拚最高關卡和每週突襲排名。")],
}

CHANNELS = [  # (아이콘 글자, 주소, {언어: 이름})
    ("N", "https://game.naver.com/lounge/nyangachi/", {"ko": "네이버 게임 라운지", "en": "NAVER Game Lounge", "ja": "NAVER Game Lounge", "zh-tw": "NAVER Game Lounge"}),
    ("X", "https://x.com/nyangachi_game", {"ko": "X", "en": "X", "ja": "X", "zh-tw": "X"}),
    ("▶", "https://www.youtube.com/@nyangachi_game", {"ko": "유튜브", "en": "YouTube", "ja": "YouTube", "zh-tw": "YouTube"}),
]

H = {
    "ko": dict(news_h="소식", ch_h="공식 채널"),
    "en": dict(news_h="News", ch_h="Official channels"),
    "ja": dict(news_h="お知らせ", ch_h="公式チャンネル"),
    "zh-tw": dict(news_h="最新消息", ch_h="官方頻道"),
}
