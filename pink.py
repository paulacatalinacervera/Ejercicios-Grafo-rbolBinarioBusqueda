historial = [ "google.com", "uniminuto.edu", "Error 404: Campus Virtual", "github.com", "stackoverflow.com" ]

def retroceder(historial, pasos):
    if pasos == 0 or len(historial):
        return historial