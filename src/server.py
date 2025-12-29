import os
from http.server import BaseHTTPRequestHandler, HTTPServer


class ContactsHandler(BaseHTTPRequestHandler):
    """Обработчик HTTP-запросов"""

    def do_GET(self):
        """Обработка GET-запросов"""
        try:
            with open("contacts.html", "r", encoding="utf-8") as file:
                html_content = file.read()

            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(html_content.encode("utf-8"))

        except FileNotFoundError:
            self.send_error(404, "Файл contacts.html не найден")
        except Exception as e:
            self.send_error(500, f"Ошибка сервера: {str(e)}")


def run_server():
    """Запуск сервера"""
    server_address = ("", 8080)
    httpd = HTTPServer(server_address, ContactsHandler)

    print("=" * 50)
    print("Веб-сервер запущен!")
    print("Адрес: http://localhost:8080")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен")
        httpd.server_close()


if __name__ == "__main__":
    run_server()

