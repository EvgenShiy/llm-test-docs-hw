import argparse
import ollama


def generate_test_scenarios(count: int, model_name: str = "qwen2.5:3b") -> str:
    prompt = f"""
Ты — опытный QA-инженер. Сгенерируй ровно {count} сценариев тестирования в формате Markdown 
для формы регистрации пользователя со следующими полями:
- ввод имени пользователя;
- ввод пароля;
- поле ввода подтверждения пароля;
- кнопка «Зарегистрировать».

Требования к сценариям:
1. Обязательно должны быть как позитивные, так и негативные сценарии.
2. Каждый сценарий должен содержать: ID и название, тип (Позитивный/Негативный), предусловия, шаги воспроизведения и ожидаемый результат.
3. Ответ верни строго в формате Markdown на русском языке без лишних вступительных фраз.
"""

    print(f"Генерация {count} тестовых сценариев с помощью модели {model_name}... Подождите немного.")

    response = ollama.chat(
        model=model_name,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]


def main() -> None:
    # Настраиваем чтение аргумента запуска из командной строки
    parser = argparse.ArgumentParser(description="Генератор тестовых сценариев с помощью Ollama")
    parser.add_argument(
        "--count",
        type=int,
        default=5,
        help="Количество генерируемых тестовых сценариев (по умолчанию: 5)"
    )
    parser.add_argument(
        "--model",
        type=str,
        default="qwen2.5:3b",
        help="Название модели в Ollama (по умолчанию: qwen2.5:3b)"
    )
    args = parser.parse_args()

    # Генерируем сценарии
    markdown_content = generate_test_scenarios(count=args.count, model_name=args.model)

    # Сохраняем результат в файл формата Markdown
    output_file = "test_scenarios.md"
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(markdown_content)

    print(f"Готово! Сценарии успешно сохранены в файл {output_file}")


if __name__ == "__main__":
    main()