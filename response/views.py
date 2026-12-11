
from django.shortcuts import render
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

# Create your views here.
def user_input(request):
    if request.method == "POST":
        user_question = request.POST.get("user_q")

        model = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0,
            groq_api_key=os.getenv("GROQ_API_KEY")
        )

        answer = model.invoke(user_question)

        return render(request, 'app1/index.html', {'response': answer.content})

    
    return render(request, 'app1/index.html')
