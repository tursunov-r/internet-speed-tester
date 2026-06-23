import requests
import time

def measure_speed(url: str, attempts: int = 10):
    times = []
    total_bytes = 0
    headers = {"User-Agent": "Mozilla/5.0"}  # чтобы не блокировали запрос

    for i in range(attempts):
        try:
            start = time.time()
            response = requests.get(url, stream=True, headers=headers, timeout=30)
            response.raise_for_status()

            bytes_downloaded = 0
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    bytes_downloaded += len(chunk)

            end = time.time()
            elapsed = end - start
            times.append(elapsed)
            total_bytes += bytes_downloaded

            print(f"Запрос {i+1}: {elapsed:.2f} сек, {bytes_downloaded/1024/1024:.2f} МБ")

        except requests.exceptions.RequestException as e:
            print(f"Ошибка при запросе {i+1}: {e}")
            continue

    if times:
        avg_time = sum(times) / len(times)
        total_mb = total_bytes / (1024 * 1024)
        speed = total_mb / sum(times)  # MB/s

        print("\nИтог:")
        print(f"Среднее время запроса: {avg_time:.2f} сек")
        print(f"Общий объём: {total_mb:.2f} МБ")
        print(f"Средняя скорость: {speed:.2f} МБ/с")
    else:
        print("\nНе удалось выполнить ни одного успешного запроса.")


if __name__ == "__main__":
    # url for file
    test_url = "https://www.google.com/imgres?q=python%20logo%204k%20png&imgurl=https%3A%2F%2Fwww.citypng.com%2Fpublic%2Fuploads%2Fpreview%2Fhd-python-logo-symbol-transparent-png-735811696257415dbkifcuokn.png&imgrefurl=https%3A%2F%2Fwww.citypng.com%2Fphoto%2F20680%2Fhd-python-logo-symbol-transparent-png&docid=zDsRe-PyGvAlQM&tbnid=bgvv-Nb8x0iRRM&vet=12ahUKEwiB4sbgiJ6VAxUjRPEDHeAvBGoQnPAOegQIGhAB..i&w=800&h=800&hcb=2&ved=2ahUKEwiB4sbgiJ6VAxUjRPEDHeAvBGoQnPAOegQIGhAB"
    measure_speed(test_url)
