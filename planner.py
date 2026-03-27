from langchain_core.prompts import PromptTemplate
from config import llm

prompt = PromptTemplate.from_template("""
너는 여행 일정 플래너야.

목적지: {destination}
기간: {days}일

항공: {flight}
숙소: {hotel}
관광지 목록: {attractions}

조건:
- 주어진 관광지를 활용해서 일정 구성
- 하루 단위 일정 작성
- 이동 동선 고려

출력 형식:

[1일차]
- ...

[2일차]
- ...
""")

def generate_plan(destination, days, flight, hotel, attractions):
    chain = prompt | llm
    result = chain.invoke({
        "destination": destination,
        "days": days,
        "flight": flight,
        "hotel": hotel,
        "attractions": attractions
    })
    return result.content