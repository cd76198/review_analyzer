"""
30 sample reviews for Day 4 "Confidence != Accuracy" verification.
Games: 발로란트(Valorant), 엘든 링(Elden Ring), 스타듀 밸리(Stardew Valley)
Categories: 명확한긍정, 명확한부정, 모호함, 엣지케이스, 중립
"""

SAMPLE_REVIEWS = [
    # 명확한 긍정 (6개)
    {"game": "발로란트", "category": "명확한긍정", "content": "발로란트 진짜 재밌어요! FPS 중 최고입니다. 타격감도 좋고 스킬 쓰는 재미가 있네요.", "label": "긍정"},
    {"game": "발로란트", "category": "명확한긍정", "content": "친구들이랑 피시방 가면 무조건 이거 합니다. 팀원들과의 소통이 너무 즐거워요.", "label": "긍정"},
    {"game": "엘든 링", "category": "명확한긍정", "content": "올해 최고의 게임. 탐험하는 맛이 일품입니다. GOTY 받을 만 하네요.", "label": "긍정"},
    {"game": "엘든 링", "category": "명확한긍정", "content": "어렵지만 보스 잡을 때의 성취감은 이루 말할 수 없습니다. 완벽한 명작입니다.", "label": "긍정"},
    {"game": "스타듀 밸리", "category": "명확한긍정", "content": "정말 힐링되는 게임입니다. 농사짓고 마을 사람들과 친해지는 게 너무 재밌어요.", "label": "긍정"},
    {"game": "스타듀 밸리", "category": "명확한긍정", "content": "만원대 게임인데 플레이 타임은 수백 시간입니다. 가성비 최고 갓겜!", "label": "긍정"},

    # 명확한 부정 (6개)
    {"game": "발로란트", "category": "명확한부정", "content": "핵쟁이 너무 많아요. 뱅가드는 일 안 합니까? 게임 망해가는 듯.", "label": "부정"},
    {"game": "발로란트", "category": "명확한부정", "content": "매칭 시스템 최악입니다. 맨날 트롤들만 팀에 걸려서 점수 다 떨어졌어요. 접습니다.", "label": "부정"},
    {"game": "엘든 링", "category": "명확한부정", "content": "난이도 조절 실패. 불합리한 패턴 투성이라 스트레스만 받습니다. 환불 완료.", "label": "부정"},
    {"game": "엘든 링", "category": "명확한부정", "content": "스토리 설명이 불친절해서 무슨 내용인지 하나도 모르겠습니다. 돈 아깝네요.", "label": "부정"},
    {"game": "스타듀 밸리", "category": "명확한부정", "content": "노가다가 너무 심해요. 힐링이라더니 완전 노동 게임입니다. 지루해서 못하겠음.", "label": "부정"},
    {"game": "스타듀 밸리", "category": "명확한부정", "content": "캐릭터 초상화가 너무 못생겼어요. 모드 없이는 도저히 볼 수가 없네요.", "label": "부정"},

    # 모호함 (8개) - AI가 헷갈려하는 주요 타겟!
    {"game": "발로란트", "category": "모호함", "content": "재밌긴 한데 솔랭하면 트롤 때문에 스트레스받아요. 친구 없으면 비추.", "label": "중립"},
    {"game": "발로란트", "category": "모호함", "content": "그래픽 좋고 총기감도 좋은데... 매칭 시스템이 구려서 포기함.", "label": "부정"},
    {"game": "발로란트", "category": "모호함", "content": "처음엔 진짜 재밌었는데 티어 올릴수록 패드립이 난무해서 채팅 끄고 해야함.", "label": "부정"},
    {"game": "엘든 링", "category": "모호함", "content": "갓겜은 맞는데 피지컬 딸리면 절대 사지마라. 키보드 부술 뻔함.", "label": "중립"},
    {"game": "엘든 링", "category": "모호함", "content": "길찾기가 너무 짜증나요. 보스전은 재밌는데 맵 돌아다니는 건 고역입니다.", "label": "중립"},
    {"game": "엘든 링", "category": "모호함", "content": "다크소울 팬이라면 추천, 뉴비라면 비추.", "label": "중립"},
    {"game": "스타듀 밸리", "category": "모호함", "content": "재밌지만 금방 질림. 그래도 초반 20시간은 꿀잼이었음.", "label": "긍정"},
    {"game": "스타듀 밸리", "category": "모호함", "content": "초반엔 재밌었는데 3년차 넘어가니까 할 게 없어서 접었습니다.", "label": "중립"},

    # 엣지 케이스 (5개) - 짧음, 슬랭, 이모지 과다
    {"game": "발로란트", "category": "엣지케이스", "content": "ㄹㅇ 발로는 갓겜임 ㅋㅋ 에임각 ㄱㄱ", "label": "긍정"},
    {"game": "발로란트", "category": "엣지케이스", "content": "🎯💥 원탭 개꿀 ㅋㅋㅋ 🔫", "label": "긍정"},
    {"game": "엘든 링", "category": "엣지케이스", "content": "망겜 ㅉㅉ", "label": "부정"},
    {"game": "엘든 링", "category": "엣지케이스", "content": "ㅇㅇ", "label": "중립"},
    {"game": "스타듀 밸리", "category": "엣지케이스", "content": "🌾🐓💕 너무 귀여워요 힐링 그 잡채", "label": "긍정"},

    # 중립 (5개) - 무난한 평가
    {"game": "발로란트", "category": "중립", "content": "킬링타임용으로 가끔 한 두 판씩 하기 좋습니다.", "label": "중립"},
    {"game": "엘든 링", "category": "중립", "content": "유튜브로 보는 게 더 재밌는 것 같아요.", "label": "중립"},
    {"game": "스타듀 밸리", "category": "중립", "content": "그냥 평범한 농사 게임입니다. 기대 안 하고 하면 할만해요.", "label": "중립"},
    {"game": "스타듀 밸리", "category": "중립", "content": "모바일로 하긴 편한데 PC판은 조작이 좀 불편함.", "label": "중립"},
    {"game": "발로란트", "category": "중립", "content": "오버워치 질릴 때 한 번씩 하면 그럭저럭 할만함.", "label": "중립"},
]

def get_sample_data():
    return SAMPLE_REVIEWS
