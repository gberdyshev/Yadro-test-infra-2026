import requests


def get_log(r):
    if r.status_code // 100 in [1, 2, 3]:
        print(f"Запрос: {r.status_code} {r.content}")
    else:
        raise Exception("Запрос завершился с кодом 4xx или 5xx!")


list_s = [
    "https://tools-httpstatus.pickup-services.com/200",
    "https://tools-httpstatus.pickup-services.com/203",
    "https://tools-httpstatus.pickup-services.com/305",
    "https://tools-httpstatus.pickup-services.com/404",
    "https://tools-httpstatus.pickup-services.com/500",
]


if __name__ == "__main__":
    for s in list_s:
        get_log(requests.get(s))
