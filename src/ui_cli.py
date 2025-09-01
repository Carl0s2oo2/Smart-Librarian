import sys 
from src.chatbot import chat_once



def main():
    print("Smart Librarian (type exit to quit)")
    while True:
        q = input("\nYou: ").strip()
        if q.lower() in {"exit" , "quit"}: break
        print("\nThinking...")
        ans = chat_once(q)
        print(f"\nSmart Librarian: {ans}\n")

if __name__ == "__main__":
    main()