from django.shortcuts import render
from .forms import ImageForm
import cv2
import os
from gtts import gTTS
from deep_translator import GoogleTranslator


def cartoonize(image_path):

    img = cv2.imread(image_path)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.medianBlur(gray, 5)

    edges = cv2.adaptiveThreshold(
        blur, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY, 9, 9
    )

    color = cv2.bilateralFilter(img, 9, 300, 300)

    cartoon = cv2.bitwise_and(color, color, mask=edges)

    cartoon_path = image_path.replace(".jpg", "_cartoon.jpg")

    cv2.imwrite(cartoon_path, cartoon)

    return cartoon_path


def generate_story(name):

    story = f"""
    Once upon a time there was a brave boy named {name}.

    One day {name} entered a magical forest.
    The animals in the forest were in trouble.

    {name} helped them with courage and kindness.

    All the animals celebrated and called {name} the hero of the forest.
    """

    return story


def index(request):

    if request.method == "POST":

        form = ImageForm(request.POST, request.FILES)

        if form.is_valid():

            name = form.cleaned_data['name']
            lang = form.cleaned_data['language']
            image = request.FILES['image']

            image_path = "media/" + image.name

            with open(image_path, "wb+") as f:
                for chunk in image.chunks():
                    f.write(chunk)

            cartoon = cartoonize(image_path)

            story = generate_story(name)

            translated = GoogleTranslator(source='auto', target=lang).translate(story)

            tts = gTTS(translated)

            audio_path = "media/story.mp3"
            tts.save(audio_path)

            return render(request, "result.html", {
                "story": translated,
                "cartoon": cartoon,
                "audio": audio_path
            })

    else:
        form = ImageForm()

    return render(request, "index.html", {"form": form})