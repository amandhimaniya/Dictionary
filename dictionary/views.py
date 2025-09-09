from django.shortcuts import render
from nltk.corpus import wordnet

def index(request):
    word = None
    meanings = []
    synonyms = []
    antonyms = []

    if request.method == "POST":
        word = request.POST.get("word", "").strip().lower()

        meanings = []
        synonyms_set = set()
        antonyms_set = set()

        if word:
            for syn in wordnet.synsets(word)[:5]:  # max 5 meanings
                meanings.append(syn.definition())
                for lemma in syn.lemmas():
                    synonyms_set.add(lemma.name())
                    for ant in lemma.antonyms():
                        antonyms_set.add(ant.name())

        # overwrite lists with safe values
        meanings = meanings if meanings else ["No meanings found"]
        synonyms = list(synonyms_set) if synonyms_set else ["No synonyms found"]
        antonyms = list(antonyms_set) if antonyms_set else ["No antonyms found"]

    return render(request, "index.html", {
        "word": word,
        "meanings": meanings,
        "synonyms": synonyms,
        "antonyms": antonyms
    })
