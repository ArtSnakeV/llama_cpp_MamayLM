from llama_cpp import Llama

model_path="models/MamayLM-Gemma-2-9B-IT-v0.1.Q8_0.gguf"

# Завантаження моделі
llm = Llama(
    model_path=model_path,
    n_ctx=4096, # Контекстне вікно (розмір контекстного вікна при роботі з моделлю)
    n_thread=8, # Кількість потоків
    n_gpu_layers=1, # Якщо без GPU (Якщо не викоритовуємо відеокарту, то 0)
)

chat_history_ids = ""

while True:
    prompt = input("User: ")
    chat_history_ids += prompt
    if prompt.lower() == "\\q" or prompt.lower() == "q" or prompt.lower() == "quit" or prompt.lower() == "exit" or prompt.lower() == "e":
        break
    bot_reply = llm(chat_history_ids, max_tokens=100, stop=["</s>"]) # max_tokens - розмір відповіді
    bot_prompt = "Bot: " + bot_reply["choices"][0]["text"]
    print(bot_prompt)
    chat_history_ids += bot_prompt
