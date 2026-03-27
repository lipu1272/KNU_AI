from tools import create_plan
from planner import generate_plan

def print_result(title, budget, flight, hotel, attractions, result):
    print("\n" + "=" * 40)
    print(f"[{title}]")
    print()

    print(f"예산: {budget}원")
    print(f"항공: {flight}")
    print(f"숙소: {hotel}")
    print(f"관광지: {attractions}")

    print("\n" + "-" * 40)
    print("[여행 일정]")
    print(result)
    print("=" * 40)


def run_scenario(title, destination, days, budget):
    flight, hotel, attractions = create_plan(budget, days)

    attraction_text = ", ".join([a["name"] for a in attractions])

    result = generate_plan(
        destination,
        days,
        str(flight),
        str(hotel),
        attraction_text
    )

    print_result(title, budget, flight, hotel, attraction_text, result)


def main():
    destination = "제주"
    days = 3

    MIN_BUDGET = 200000
    MAX_BUDGET = 800000

    run_scenario("💸 최소 비용 여행", destination, days, MIN_BUDGET)
    run_scenario("💎 최대 비용 여행", destination, days, MAX_BUDGET)


if __name__ == "__main__":
    main()