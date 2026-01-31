from tkinter import filedialog

import tkinter as tk
from google import genai

class PersonaChatBot:
    def __init__(self, apiKey):
        self.client = genai.Client(api_key=apiKey)
        self.model = 'gemini-flash-latest'
        self.messages = []

    def select_file(self):
        root = tk.Tk()
        root.withdraw()
        file_path = filedialog.askopenfilename(filetypes=[("TXT files", "*.txt")])
        root.destroy()
        return file_path

    def read_messages_history(self):
        self.messages = []
        file_path = self.select_file()
        if not file_path:
            return
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            # Убираем символы переноса строки
            lines = [line.strip() for line in lines]
            self.messages = lines

    def createAnswer(self, incomingMessage):

        prompt = f"""Ты должен ответить точно в стиле конкретного человека. Ниже приведены примеры того, как этот человек пишет сообщения:

        Примеры сообщений этого человека:
        {self.messages}

        Вот новое сообщение, на которое нужно ответить:
        "{incomingMessage}"

        ТВОЯ ЗАДАЧА:
        1. Проанализируй стиль общения человека по примерам выше
        2. Ответь на сообщение ТОЧНО в его стиле
        3. Сохрани:
           - Уровень формальности/неформальности
           - Частые слова и выражения
           - Длину предложений
           - Использование знаков препинания и эмодзи
           - Общий тон и эмоции

        ВАЖНО:
        - Не упоминай, что ты ИИ или бот
        - Не говори о "стиле" или "анализе"
        - Просто ответь естественно, как этот человек
        - Ответ должен быть максимально похож на примеры выше

        Ответ (только текст ответа, без кавычек и пояснений):"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        print(response.text)

    def createText(self):
        prompt = f"""Ты должен ответить точно в стиле конкретного человека. Ниже приведены примеры того, как этот человек пишет сообщения:

                Примеры сообщений этого человека:
                {self.messages}

                ТВОЯ ЗАДАЧА:
                1. Проанализируй стиль общения человека по примерам выше
                2. Придумать что этот человек мог бы сказать для начала обсуждения
                3. Сохрани:
                   - Уровень формальности/неформальности
                   - Частые слова и выражения
                   - Длину предложений
                   - Использование знаков препинания и эмодзи
                   - Общий тон и эмоции

                ВАЖНО:
                - Не упоминай, что ты ИИ или бот
                - Не говори о "стиле" или "анализе"
                - Просто ответь естественно, как этот человек
                - Ответ должен быть максимально похож на примеры выше

                Ответ (только текст ответа, без кавычек и пояснений):"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        print(response.text)

