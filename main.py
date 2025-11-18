import requests
import argparse
import os
from dotenv import load_dotenv
from urllib.error import HTTPError


def get_exchange_rates(api_key, base_currency):
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{base_currency}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()["conversion_rates"]


def get_convert_amount(money_amount, currency_list, target_rate):
    convert_amount = currency_list[target_rate] * money_amount

    return convert_amount


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")
    parser = argparse.ArgumentParser(description="Конвертер валют")

    parser.add_argument("-b", "--base", help="Введите код базовой валюты(Например, RUB:)", default='RUB')
    parser.add_argument("-t", "--target", help="Введите код базовой валюты(Например, EUR:):", default='EUR')
    parser.add_argument("-a", "--amount", help="Введите сумму:", default=1000, type=float)

    args = parser.parse_args()

    try:
        currency_list = get_exchange_rates(api_key, args.base.upper())
        print(f"Конвертированная сумма: {get_convert_amount(args.amount, currency_list, args.target.upper())} {args.target.upper()}")
    except HTTPError:
        print("Произошла ошибка!")


if __name__ == '__main__':
    main()
