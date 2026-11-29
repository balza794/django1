from django.shortcuts import render
from .forms import FormContatto
from django.http import HttpResponse
# Create your views here.
# def contatti(request):
#     form = FormContatto()
#     context = {"form": form}
#     return render(request, "forms_app/contatto.html", context)
def contatti(request):
    # Se la richiesta è di tipo POST, allora possiamo processare i dati 
    if request.method == "POST":
        #Creiamo l'istanza del form e la popoliamo con i dati della post request (processo di "binding")
        form = FormContatto(request.POST)
        # is_valid() controlla se il form inserito è valido 
        if form.is_valid():
            #A questo punto possiamo usare i dati validi 
            #tenere a mente che cleened_data["nome_dato"] ci permette di accedere ai dati validati e convertirtiti in tipi standard di python
            print("Il form è valido!")
            print("NOME: ", form.cleaned_data["nome"])
            print("COGNOME: ", form.cleaned_data["cognome"])
            print("EMAIL: ", form.cleaned_data["email"])
            print("CONTENUTO: ", form.cleaned_data["contenuto"])
            #Salviamo i dati nel database
            print("Salvo il contatto nel database")
            nuovo_contatto = form.save()
            print("new_post: ", nuovo_contatto)
            print(nuovo_contatto.nome)
            print(nuovo_contatto.cognome)
            print(nuovo_contatto.email)
            print(nuovo_contatto.contenuto)
            #Ringrazio l'utente per averci contattato - volendo possiamo effettuare un redirect ad una pagina specifica
            return HttpResponse("<h1>Grazie per averci contattato!</h1>")
    #Se la richiesta HTTP usa il metodo GET o qualsiasi altro metodo allora creo il form di default vuoto
    else:
        form = FormContatto()

    #arriviamo a questo punto se si tratta della prima volta che la pagina viene richiesta(con metodo GET), o se il form non è valido e ha errori 
    context = {"form": form}
    return render(request, "forms_app/contatto.html", context)