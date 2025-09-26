import re
#valida se a url do mongodb esta no formato correto
def uri_valida(uri):
    padrao = r"^mongodb\+srv:\/\/.*"
    return bool(re.match(padrao,uri))

