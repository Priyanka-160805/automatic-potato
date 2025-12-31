import google.generativeai as genai
genai.configure(api_key ="AIzaSyA-8D6pnXs2-imXbdlliiUsgEfnsoNONCI")
model = genai.GenerativeModel("gemini-2.5-flash")
chat=model.start_chat(history=[])
print("bob the chat bot")


while True:
    user_input=input('user : ')

    if user_input.lower() == "bye":
         print("kelambu kelambu")

    response = chat.send_message(user_input)
    print("bob AI :", response.text)
                
