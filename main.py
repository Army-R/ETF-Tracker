# main.py

from etf_list import ETF_LIST
from news import get_energy_news
from etf_data import analyze_etf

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
        elif choice == "4":
            print("\n👋 Exiting ETF Tracker. Goodbye!")
            break
        else:
            print("\n⚠️ Invalid choice. Please select a number between 1 and 4.")

def main():
    for symbol in ETF_LIST:
        analyze_etf(symbol)

    get_energy_news()

if __name__ == "__main__":
    menu()
