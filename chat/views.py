from django.shortcuts import render
from .forms import *
from decouple import config
from perplexity import Perplexity

client = Perplexity(api_key=config("PERPLEXITY_API_KEY"))

def get_ai_response(image_path):
    try:

        prompt = f"This is an image of an injured animal. suggest me some animal medicine"


        completion = client.chat.completions.create(
            model="sonar-pro",
            messages=[{"role": "user", "content": prompt}]
        )

        return completion.choices[0].message.content
    except Exception as e:
        return f"AI processing failed: {str(e)}"


def ChatForm(request):
    response = None
    img_obj = None

    if request.method == 'POST':
        form = Animalform(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            img_obj = form.instance
            image_path = img_obj.image.path

            # Get response from Gemini
            response = get_ai_response(image_path)

            return render(request, 'ChatForm.html', {
                'form': form,
                'img_obj': img_obj,
                'response': response
            })
    else:
        form = Animalform()

    return render(request, 'ChatForm.html', {'form': form})
