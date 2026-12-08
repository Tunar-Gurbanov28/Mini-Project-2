import os
from dotenv import load_dotenv
from google import genai


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)


print("Добро пожаловать в игру «Угадай животное»!")
print()

command = input("Напишите START, чтобы начать игру: ")

if command.upper() == "START":

    print("\nGemini придумывает животное...")

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="""
        Придумай одно случайное животное и три запрещённых
        слова, которые нельзя использовать при объяснении
        этого животного.

        Ответ дай строго в таком формате:

        Животное: НАЗВАНИЕ

        Запрещённые слова:
        1. Слово
        2. Слово
        3. Слово

        Пиши на русском языке.
        Не добавляй лишний текст.
        """
    )

    print()
    print(response.text)

else:
    print("Неверная команда! Попробуй ещё раз.")