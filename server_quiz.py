import http.server
import socketserver
import webbrowser
import random
import json

# ==============================================================================
# ПРОЕКТ ПО АЛГОРИТМИЗАЦИИ И ПРОГРАММИРОВАНИЮ (1 КУРС)
# Тема: Веб-игра «Cyber-Vibe Quiz» (Интерактивная викторина с системой комбо-очков)
# ==============================================================================

PORT = 8000

# 1. СТРУКТУРА ДАННЫХ: Список словарей (аналог базы данных вопросов)
QUESTIONS_DB = [
    {
        "q": "Какой язык программирования чаще всего используют для создания нейросетей и ИИ?",
        "options": ["Python", "HTML", "Pascal", "1C"],
        "answer": 0
    },
    {
        "q": "Что в IT-сленге означает слово «баг» (bug)?",
        "options": ["Новый крутой алгоритм", "Ошибка в коде программы", "Вирус-вымогатель", "Быстрый интернет"],
        "answer": 1
    },
    {
        "q": "Как называется популярный движок для создания 3D-игр (Fortnite, S.T.A.L.K.E.R. 2)?",
        "options": ["Photoshop", "Unreal Engine", "Excel", "Blender"],
        "answer": 1
    },
    {
        "q": "Что такое «дедлайн» (deadline) у программистов?",
        "options": ["Крайний срок сдачи проекта", "Выключение компьютера", "Бесконечный цикл", "Удаление базы данных"],
        "answer": 0
    },
    {
        "q": "Какая структура данных работает по принципу «первым пришёл — последним ушёл»?",
        "options": ["Очередь (Queue)", "Массив (Array)", "Стек (Stack)", "Дерево (Tree)"],
        "answer": 2
    },
    {
        "q": "Что означает аббревиатура ИИ (AI)?",
        "options": ["Интернет-информация", "Искусственный интеллект", "Информационный интерфейс", "Индекс алгоритма"],
        "answer": 1
    }
]


# 2. АЛГОРИТМ ПОЛУЧЕНИЯ СЛУЧАЙНЫХ ВОПРОСОВ И РАСЧЁТА РАНГА
def get_shuffled_questions(count=5):
    # Создаём копию списка и перемешиваем алгоритмом Фишера-Йейтса (random.sample)
    return random.sample(QUESTIONS_DB, min(count, len(QUESTIONS_DB)))


def calculate_rank(score):
    # Ветвление (if-elif-else) для определения ранга игрока по набранным очкам
    if score >= 700:
        return "Кибер-гений / Senior 💻🔥"
    elif score >= 400:
        return "Уверенный Middle 🚀"
    elif score >= 200:
        return "Продвинутый Junior ⚡"
    else:
        return "Новичок в IT 🐣"


# 3. ВЕБ-СЕРВЕР НА PYTHON (без установки сторонних библиотек)
class QuizHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Если браузер запрашивает главную страницу — отдаём файл сайта
        if self.path == "/":
            self.path = "/cyber_vibe_quiz.html"
        # Если сайт запрашивает новые перемешанные вопросы через API
        elif self.path == "/api/questions":
            self.send_response(200)
            self.send_header("Content-type", "application/json; charset=utf-8")
            self.end_headers()
            questions = get_shuffled_questions(5)
            self.wfile.write(json.dumps(questions, ensure_ascii=False).encode("utf-8"))
            return
        return super().do_GET()


if __name__ == "__main__":
    print(f"Сервер запущен! Откройте в браузере: http://localhost:{PORT}")
    print("Для остановки сервера нажмите Ctrl+C")
    
    # Автоматически открываем браузер с игрой
    webbrowser.open(f"http://localhost:{PORT}")
    
    with socketserver.TCPServer(("", PORT), QuizHandler) as httpd:
        httpd.serve_forever()
