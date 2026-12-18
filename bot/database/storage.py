#storage.py
# Archivo no usado de momento
# Cada usuario tiene su lista
listas_super = {}

def get_lista(user_id):
    return listas_super.setdefault(user_id, [])

def get_lista2(user_id):
    return listas_super.setdefault(user_id, [])

def context_ChatGpt(context,):
    return context.setdefault([])