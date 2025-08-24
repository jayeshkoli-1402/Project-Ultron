import wikipedia
import time


def typing(text, delay=0.05):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()  


welcome = "Good afternoon User, My name is Ultron, I can gather information from Wikipedia about all things!"
typing(welcome)

queryq = "\n\nWhat do you want to search:"
typing(queryq, delay=0.05)
queryq = input("")  

results = wikipedia.search(queryq)

if not results:
    typing("Bot: Sorry, no results found.")
else:
    typing("\nBot: I found these results:\n")

    for i, result in enumerate(results[:5], start=1):
        typing(f"{i}. {result}", delay=0.02)

    choice = int(input("\nEnter the number of your choice: "))

    if 1 <= choice <= len(results[:5]):
        selected_title = results[choice - 1]

        page = wikipedia.page(selected_title, auto_suggest=False)

        typing(f"\nTitle: {page.title}\n", delay=0.03)
        typing(page.content[:1000], delay=0.001) 
    else:
        typing("Bot: Invalid choice.")
