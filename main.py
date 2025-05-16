# main.py

from etf_data import analyze_etf
from news_router import get_related_news
from related_data import get_related_info
from prices_dynamic import get_technical_indicators

def menu():
    etf_options = {
        "1": "XLE",
        "2": "IHE",
        "3": "IHAK"
    }

    while True:
        print("\n📊 === ETF Tracker Menu ===")
        for key, etf in etf_options.items():
            print(f"{key}. {etf}")
        print("4. Exit")

        choice = input("Select an ETF to analyze (1-4): ").strip()

        if choice in etf_options:
            selected_etf = etf_options[choice]
            print(f"\n📈 Analyzing {selected_etf}...\n")
            analyze_etf(selected_etf)
            get_technical_indicators(selected_etf)
            print("\n🔔 Related Data\n")
            get_related_info(selected_etf)
            get_related_news(selected_etf)
        elif choice == "4":
            print("\n👋 Exiting ETF Tracker. Goodbye!")
            break
        else:
            print("\n⚠️ Invalid choice. Please select a number between 1 and 4.")

if __name__ == "__main__":
    menu()
