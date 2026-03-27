from models import Flight, Hotel

# 항공편
flights = [
    Flight(name="저가항공", price=100000),
    Flight(name="일반항공", price=200000),
]

# 숙소
hotels = [
    Hotel(name="게스트하우스", price_per_night=30000),
    Hotel(name="호텔", price_per_night=100000),
]

# 관광지
attractions = [
    {"name": "한라산", "type": "자연"},
    {"name": "성산일출봉", "type": "자연"},
    {"name": "협재해수욕장", "type": "해변"},
    {"name": "동문시장", "type": "시장"},
    {"name": "카페 거리", "type": "휴식"},
    {"name": "오름 탐방", "type": "자연"},
]