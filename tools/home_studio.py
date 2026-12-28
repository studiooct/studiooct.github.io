"""스튜디오 첫 화면(index.html)의 글, 네 언어. 만드는 곳은 build.py 의 build_home, 모양은 studio.css.

첫 화면은 스튜디오가 만드는 것(게임과 에셋)을 한눈에 보여 주는 차분한 틀이다. 귀여움과 픽셀은 작품 칸 안과 게임별 페이지에만 둔다.
새 작품이 생기면 build_home 의 칸을 하나 더한다. 게임 하나의 소식은 그 게임의 페이지에 넣는다.
"""
SUPPORT = "support@studiooct.com"
BUSINESS = "business@studiooct.com"

S = {
    "ko": dict(
        title="스튜디오 옥트 Studio Oct: 게임과 게임 에셋",
        desc="스튜디오 옥트는 서울에 있는 작은 게임 스튜디오예요. 냥아치 키우기와 스타트업 키우기를 서비스하고, 유니티용 3D 캐릭터 SD Dolls를 만들어요.",
        games="게임", assets="에셋", studio="스튜디오", contact="문의", asset="에셋", game="게임",
        h1="게임을 만들고,<br>게임에 쓰이는 캐릭터도 만들어요",
        lead="스튜디오 옥트는 서울에 있는 작은 게임 스튜디오예요.",
        games_p="지금 바로 내려받아 즐길 수 있어요.",
        assets_h="게임 에셋", assets_p="다른 개발자도 자기 게임에 쓸 수 있는 3D 캐릭터를 만들고 있어요.",
        sd_h="꾸미고, 싸우고, 일하는 SD 캐릭터",
        sd_p="완성된 캐릭터 12명을 바로 쓰거나 얼굴, 머리, 옷을 섞어 새 캐릭터를 만들 수 있어요. RPG에도, 가게를 꾸리는 게임에도 어울려요.",
        sd_state="itch.io에서 판매 중", sd_buy="itch.io에서 구매하기", sd_sale="1월 11일까지 30% 할인", sd_more="SD Dolls 자세히 보기 (영어)",
        nums=[("12", "캐릭터"), ("129", "동작"), ("12", "무기"), ("27", "요리, 낚시 같은 활동")],
        studio_p="떠오른 게임을 만들어 내놓는 작은 스튜디오예요. 장르를 가리지 않고, 아이디어가 게임이 될 때까지 하나씩 꾸준히 만들어요.",
        c1="게임, 에셋 문의", c1p="오류, 결제, 사용 방법이 궁금할 때 보내 주세요.",
        c2="비즈니스 문의", c2p="제휴, 협업, 취재 요청은 여기로 보내 주세요.",
        stop="움직임 멈추기", play="다시 움직이기"),
    "en": dict(
        title="Studio Oct: games and game assets",
        desc="Studio Oct is a small game studio in Seoul. We run Kitty Kingpin and Grow My Startup, and we make SD Dolls, a 3D character pack for Unity.",
        games="Games", assets="Assets", studio="Studio", contact="Contact", asset="Asset", game="Game",
        h1="We make games,<br>and characters for yours",
        lead="Studio Oct is a small game studio in Seoul.",
        games_p="Out now and free to download.",
        assets_h="Game assets", assets_p="3D characters that other developers can use in their own games.",
        sd_h="Chibi characters that dress up, fight and work",
        sd_p="Use one of the 12 finished characters, or mix faces, hair and outfits to make your own. They fit RPGs as well as shop and farm games.",
        sd_state="Out now on itch.io", sd_buy="Buy on itch.io", sd_sale="30% off until January 11", sd_more="See SD Dolls",
        nums=[("12", "characters"), ("129", "motions"), ("12", "weapons"), ("27", "activities like cooking and fishing")],
        studio_p="We're a small studio that turns ideas into games and releases them. Any genre is welcome, and we keep at each one until it becomes a game.",
        c1="Games and assets", c1p="Bugs, purchases or how something works.",
        c2="Business", c2p="Partnerships, collaborations and press.",
        stop="Pause motion", play="Play motion"),
    "ja": dict(
        title="Studio Oct：ゲームとゲームアセット",
        desc="Studio Octはソウルにある小さなゲームスタジオです。「にゃんピラ育成」「こつこつ社長」を配信し、Unity向け3Dキャラクター「SD Dolls」を作っています。",
        games="ゲーム", assets="アセット", studio="スタジオ", contact="お問い合わせ", asset="アセット", game="ゲーム",
        h1="ゲームも、<br>ゲームで使うキャラクターも",
        lead="Studio Octは、ソウルにある小さなゲームスタジオです。",
        games_p="今すぐ無料でダウンロードして遊べます。",
        assets_h="ゲームアセット", assets_p="ほかの開発者の方にも使っていただける3Dキャラクターを作っています。",
        sd_h="着せ替えて、戦って、働くSDキャラクター",
        sd_p="完成したキャラクター12人をそのまま使うことも、顔・髪・服を組み合わせて新しいキャラクターを作ることもできます。RPGにも、お店を営むゲームにも合います。",
        sd_state="配信準備中", sd_more="SD Dollsを詳しく見る（英語）",
        nums=[("12", "キャラクター"), ("129", "モーション"), ("12", "武器"), ("27", "料理や釣りなどの作業")],
        studio_p="思いついたゲームを形にして届ける小さなスタジオです。ジャンルを問わず、アイデアがゲームになるまで一つずつ作っています。",
        c1="ゲーム・アセットについて", c1p="不具合、購入、使い方のご質問はこちらへ。",
        c2="ビジネス", c2p="提携、共同制作、取材のご依頼はこちらへ。",
        stop="動きを止める", play="動きを再生する"),
    "zh-tw": dict(
        title="Studio Oct：遊戲與遊戲素材",
        desc="Studio Oct 是位於首爾的小型遊戲工作室，營運《喵混混養成記》與《小公司大老闆》，並製作 Unity 3D 角色素材 SD Dolls。",
        games="遊戲", assets="素材", studio="工作室", contact="聯絡我們", asset="素材", game="遊戲",
        h1="我們做遊戲，<br>也做遊戲裡的角色",
        lead="Studio Oct 是位於首爾的小型遊戲工作室。",
        games_p="現在就能免費下載遊玩。",
        assets_h="遊戲素材", assets_p="製作其他開發者也能用在自己遊戲裡的 3D 角色。",
        sd_h="能換裝、能戰鬥、也能工作的 Q 版角色",
        sd_p="可以直接使用 12 位完成的角色，也能搭配臉型、髮型和服裝，組出新的角色。RPG 和經營類遊戲都適合。",
        sd_state="即將推出", sd_more="查看 SD Dolls（英文）",
        nums=[("12", "角色"), ("129", "動作"), ("12", "武器"), ("27", "料理、釣魚等活動")],
        studio_p="我們是把遊戲點子做出來並推出的小型工作室。不拘遊戲類型，一款一款踏實開發，直到點子變成真正的遊戲。",
        c1="遊戲與素材", c1p="錯誤回報、購買或使用方式，請寄到這裡。",
        c2="商務合作", c2p="合作、共同開發與媒體採訪，請寄到這裡。",
        stop="停止動畫", play="播放動畫"),
}
