def generate_story(name):

    story = f"""
    Once upon a time there was a brave boy named {name}.

    One day {name} went into a magical forest.
    He met talking animals and helped them solve problems.

    The animals loved {name} and called him the hero of the forest.
    """

    return story
def index(request):

    if request.method == 'POST':

        form = ImageForm(request.POST, request.FILES)

        if form.is_valid():

            name = form.cleaned_data['name']
            lang = form.cleaned_data['language']
            image = request.FILES['image']

            path = "media/" + image.name

            with open(path,'wb+') as f:
                for chunk in image.chunks():
                    f.write(chunk)

            cartoon = cartoonize(path)

            story = generate_story(name)

            translated = GoogleTranslator(source='auto', target=lang).translate(story)
            tts = gTTS(translated,lang=lang)

            audio_path = "media/story.mp3"
            tts.save(audio_path)

            return render(request,'result.html',{
                'story':translated,
                'cartoon':cartoon,
                'audio':audio_path
            })

    else:
        form = ImageForm()

    return render(request,'index.html',{'form':form})