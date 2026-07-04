from deep_translator import GoogleTranslator

def translate_english_to_italian(english_sentence):
    try:
        translator = GoogleTranslator(source='en', target='it')
        return translator.translate(english_sentence)
    except Exception as error:
        return f"Could not translate. Error: {error}"


print("   🌍 WELCOME TO THE ENGLISH -> ITALIAN TRANSLATOR!  ")
print("📖 Type any English sentence and I'll translate it to Italian.")
print("🚪 Type 'quit' or 'exit' to stop the program.")


try:
    while True:
        user_input = input("\n✏️  Your sentence in English: ")
        user_input = user_input.strip()

        if user_input.lower() in ('quit', 'exit', 'q'):
            print("👋 Okay, goodbye! Arrivederci!🍕✨")
            break

        if user_input == "":
            print("  You didn't type anything. Please write a sentence.👀")
            continue

        print("⏳ Translating... please wait.")
        italian_translation = translate_english_to_italian(user_input)
        print(f"🇮🇹 Italian: {italian_translation}")
       
except EOFError:
    print("\n\n👋 Goodbye! Arrivederci!🍕✨")